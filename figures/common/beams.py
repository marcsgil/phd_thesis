"""Shared beam-simulation and colour tools for thesis figures.

Pure NumPy (works both in a normal Python env and inside Blender's Python).
Units are dimensionless: lengths in units of the focal length f (longitudinal)
and the input beam radius w_in (transverse), with lambdabar = w_in^2 / (4 f)
unless chosen otherwise.

Conventions match the thesis:
  * coordinates: y points up, x horizontal, z along propagation (right-handed);
    arrays are indexed [y, x], so rows are y and an array displays upright as an image;
  * free propagation U = exp(-i z p^2 / (2 lambdabar)), thin lens exp(-i x^2 / (2 lambdabar f));
  * 1/q = 1/R - 2i lambdabar/w^2, and a lens maps 1/q -> 1/q - 1/f.
"""
import numpy as np


# ----------------------------------------------------------------------------
# Grid and free propagation (paraxial angular spectrum)
# ----------------------------------------------------------------------------
class Grid:
    """Square transverse grid. Arrays are indexed [y, x] (rows = y, pointing up)."""

    def __init__(self, n=320, half_width=5.0, lambdabar=0.25):
        self.n, self.half_width, self.lambdabar = n, half_width, lambdabar
        self.x = np.linspace(-half_width, half_width, n, endpoint=False)
        self.X, self.Y = np.meshgrid(self.x, self.x, indexing="xy")
        kk = 2 * np.pi * np.fft.fftfreq(n, d=self.x[1] - self.x[0])
        KX, KY = np.meshgrid(kk, kk, indexing="xy")
        self._H = lambdabar * (KX**2 + KY**2) / 2

    def propagate(self, U, z):
        """Free paraxial propagation by a distance z (z may be negative)."""
        return np.fft.ifft2(np.fft.fft2(U) * np.exp(-1j * self._H * z))

    def lens(self, fx=np.inf, fy=np.inf):
        """Thin (possibly astigmatic) lens; use np.inf for an unfocused axis."""
        return np.exp(-1j * (self.X**2 / fx + self.Y**2 / fy) / (2 * self.lambdabar))

    def gaussian(self, q):
        """Circular Gaussian exp(-r^2/w^2 + i r^2/(2 lambdabar R)) for beam parameter q."""
        return np.exp(1j * (self.X**2 + self.Y**2) / (2 * self.lambdabar * np.conj(q)))

    def moment_widths(self, U):
        """Second-moment widths (w_x, w_y) = 2*sigma of |U|^2."""
        I = np.abs(U) ** 2
        I = I / I.sum()
        return np.sqrt(4 * (I * self.X**2).sum()), np.sqrt(4 * (I * self.Y**2).sum())


def propagate_1d(x, u, z, lambdabar):
    """Free paraxial propagation of a 1D envelope u(x) by z (scalar or 1D array).

    Returns an array of shape (len(z), len(x)) for array z, or (len(x),) for scalar z.
    """
    p = lambdabar * 2 * np.pi * np.fft.fftfreq(len(x), d=x[1] - x[0])
    phase = np.exp(-1j * np.multiply.outer(np.atleast_1d(z), p**2) / (2 * lambdabar))
    U = np.fft.ifft(np.fft.fft(u) * phase, axis=-1)
    return U if np.ndim(z) else U[0]


# ----------------------------------------------------------------------------
# Beijersbergen pi/2 converter: identical cylindrical lenses focusing in y
# ----------------------------------------------------------------------------
def beijersbergen_converter(grid=None, f=1.0):
    """Return (field(z), L) for a first-order diagonal HG input through the converter.

    Lens 1 at z = 0, lens 2 at z = L = sqrt(2) f, both with f_y = f, f_x = inf.
    Input: w_in^2 = 4 lambdabar f and 1/R_in = (1 - sqrt 2)/(2 f).
    The input (|1,0> + |0,1>)/sqrt 2 (lobes along x = y) leaves with l = -1;
    the other diagonal, d_1 = (|1,0> - |0,1>)/sqrt 2, leaves with l = +1 (as in the text).
    """
    g = grid or Grid(lambdabar=0.25 * f)
    L = np.sqrt(2) * f
    q_in = -f / np.sqrt(2) + 1j * (1 + 1 / np.sqrt(2)) * f
    lens = g.lens(fy=f)
    U0 = (g.X + g.Y) * g.gaussian(q_in)          # first-order HG along x = y
    U1 = U0 * lens
    U2 = g.propagate(U1, L) * lens

    def field(z):
        if z <= 0:
            return g.propagate(U0, z)
        if z <= L:
            return g.propagate(U1, z)
        return g.propagate(U2, z - L)

    return field, L


# ----------------------------------------------------------------------------
# Colour: warm "laser" map that fades to transparent (for white paper)
# ----------------------------------------------------------------------------
LASER_STOPS = np.array([0.0, 0.35, 0.7, 1.0])
LASER_COLORS = np.array([[0.70, 0.02, 0.06],
                         [0.90, 0.10, 0.05],
                         [1.00, 0.45, 0.05],
                         [1.00, 0.85, 0.35]])


def laser_cmap(t):
    """Map t in [0, 1] to RGB with the thesis laser palette."""
    return np.stack([np.interp(t, LASER_STOPS, LASER_COLORS[:, i]) for i in range(3)], -1)


def intensity_rgba(grid, U, crop=1.15, gain=1.15):
    """RGBA image of |U|^2 (normalised), softly cropped at `crop` x moment width.

    Rows are y (up), columns are x.
    """
    I = np.abs(U) ** 2
    wx, wy = grid.moment_widths(U)
    I = I / I.max()
    rho2 = (grid.X / (crop * wx)) ** 2 + (grid.Y / (crop * wy)) ** 2
    alpha = np.clip(I * gain, 0, 1) * np.exp(-rho2**3)
    return np.concatenate([laser_cmap(I), alpha[..., None]], -1).astype(np.float32)
