# PhD thesis — Marcos Gil de Oliveira (UFF, advisor A. Z. Khoury)

LaTeX thesis on paraxial optics, from linear propagation to nonlinear (Kerr) and quantum effects.
Collaboration with A. Bramati and M. J. Jacquet (Laboratoire Kastler Brossel, Paris).

## The argument

**Part I must lead to Part II.** Every topic in Part I should be there because Part II uses it.
Part II is built on the three first-author papers in `papers/main_first_author/`.

Chapter 1 is the Introduction, so thesis chapter numbers are one higher than the list positions below.

### Part I — Linear paraxial systems
1. *Free propagation of paraxial systems* (thesis Ch. 2): paraxial equation as a Schrödinger
   equation with operators x̂, p̂ ([x̂,p̂] = iƛ), Hermite- and Laguerre-Gaussian modes, ladder
   operators, Gouy phase. Ends with the propagation formulas: angular spectrum and Fresnel integral.
2. *Numerical propagation* (thesis Ch. 3): DFT/FFT, angular-spectrum and split-step methods.

### Part II — Nonlinear paraxial systems (a methods chapter, then one chapter per paper)
0. *Nonlinear Schrödinger fields: models and methods*: the generalized NLS/GPE (Kerr term,
   potential, losses, pump); its two realizations (Kerr propagation in z, polariton fluid in t);
   field quantization; mean field plus Bogoliubov fluctuations; Wigner/TWA; split-step integration.
   The paper chapters reuse this toolkit instead of re-deriving it.
1. *Classical propagation in Kerr media* ← arXiv **2403.04048**, "Radial-angular coupling in self
   phase modulation with structured light". An LG₀,ℓ₀ pump generates radial modes p = 0…|ℓ₀| in the
   focal zone (in a basis of waist w₀/√3). In the diffraction zone, Gouy phase matching Φ_p(z)
   populates higher p. Uses LG waist-change coefficients Λ and split-step numerics (StructuredLight.jl).
2. *Quantum correlations in Kerr media* ← arXiv **2611.41742**, "Chiral relations for entanglement in
   quantum self-phase modulation". Quantized field and mode operators a(v), with fluctuations
   E = α_c + η. At O(z), only the anomalous correlation survives. Chiral selection rule
   ℓ₁ + ℓ₂ = 2ℓ₀, p ≤ p_max. Duan and Hyllus–Eisert witnesses, genuine multipartite entanglement,
   diffraction-free Bogoliubov solution, experimental proposal (Rb vapor, homodyne detection, LG sorter).
3. *Kerr media as a simulation platform for the Hawking effect* ← arXiv **2512.17807**, "Momentum
   correlations of the Hawking effect in a quantum fluid". 1D driven-dissipative polariton GPE,
   acoustic horizon, truncated Wigner simulations (GeneralizedGrossPitaevskii.jl), windowed-Fourier
   momentum g². The Hawking–partner and Hawking–witness (greybody) channels have comparable strength.

**All three Part II chapters share one equation.** The Hawking chapter uses the same nonlinear
Schrödinger / Gross–Pitaevskii equation as the Kerr chapters, plus losses (-iγ/2) and a coherent pump
F. So the theoretical methods are the same: mean field plus Bogoliubov fluctuations, Wigner/TWA,
split-step numerics. Only the platform differs: a polariton field in a microcavity, evolving in t,
instead of light propagating in a Kerr medium, evolving in z.

### Threads linking the two parts
- Paraxial equation ↔ Schrödinger; with Kerr → NLS/GPE (z plays the role of t): fluids of light.
- LG modes, waists and Gouy phase are used directly in the Kerr chapters (selection rules, Λ
  coefficients, Gouy phase matching).
- Angular-spectrum, DFT and split-step numerics are reused in the Kerr and GPE/TWA simulations.

When writing or reviewing Part I, point out which Part II tool a section prepares. Material that
Part II doesn't use belongs in an appendix, not in the main text.

### Appendices (material outside the main argument)
Kept because it is interesting and uses the Part I machinery, but not needed by Part II:
- *ABCD paraxial systems*: thin lenses and the q law, ABCD matrices as symplectic matrices,
  quadratic Hamiltonians, elementary operators (Q_c, D_m, J_b), decompositions, Collins integral,
  fractional Fourier transform, imaging and Fourier systems.
- *Design of a free-space channel*.
- *Astigmatic mode converters*.

Links from the appendices to Part II are analogies, not dependencies: ABCD and Bogoliubov
transformations are both symplectic, and the LG waist change is the scaling operator D_m.

## Conventions
- Carrier e^{ikz}, envelope u(x,z). Paraxial equation in 1D: ∂ₓ²u + 2ik ∂_z u = 0.
- Fourier transform: ũ(κ) = ∫ u(x) e^{-iκx} dx, inverse with 1/2π. Free propagation multiplies
  ũ by exp(-iκ²z/2k). Fresnel kernel: √(k/2πiz) exp[ik(x-x')²/2z].
- ƛ = 1/k is written `\lambdabar`; p̂ = -iƛ ∂ₓ.
- Moments: subscript z means "at plane z" (x̂_z, Δx_z); subscript 0 is the input plane.
  The waist position is z_w (not z_0). Never write a bare "waist": say "waist plane" for the
  location, "waist width" for the rms Δx_{z_w}, and "waist spot size" for the Gaussian w₀.
- No kets in Part I: envelopes are functions in L²(ℝ). Write operator actions as x̂u, inner
  products as ⟨v,u⟩ = ∫v*u dx (antilinear in the first slot), and ⟨Â⟩ = ⟨u,Âu⟩. Kets are
  reserved for quantum states of the field in Part II.
- Operators always carry hats (x̂, p̂, Â, the identity Î), including generic ones in propositions.
  Centered operators are ΔÂ = Â − ⟨Â⟩Î, with variance ΔA² = ⟨ΔÂ²⟩ (as Δx̂_z, Δx_z²).
- A subscript on u means only the plane (u_z, u₀ = input envelope). Modes have their own names,
  with the beam parameter as an argument: HG_m(x;q), HG_{nm}(x,y;q_x,q_y), LG_{pℓ}(r,φ;q).
  The fundamental Gaussian is G(x;q), with a(q)G = 0 (HG₀ = G). Its Gouy phase is inside it:
  G(x;q) = e^{-iζ(q)/2} N(q) exp[ix²/2ƛq*], with ζ(q) = arctan(Re q/Im q) (zero at the waist
  plane), chosen so that 𝒯̂_z G(x;q) = G(x;q+z) exactly.
- Part I ladder operators are sans-serif, \hat{\mathsf{a}}(q), to distinguish them from the
  photon operators â(v) of Part II.
- Physics sign convention (i, e^{-iωt}). Older optics papers (e.g. Nazarathy & Shamir 1982) use the
  engineering j, with opposite phase signs: convert before quoting.
- Text is in English (abnTeX2 template, so some template text is in Portuguese).

## Build and references
- Build: `latexmk -pdf main.tex`. Single source file `main.tex`; bibliography in `refs.bib`.
- Citations: `abntex2cite` with `[num]`, set to square brackets via `\citebrackets[]`.
- References are managed in Zotero (PDFs live outside the repo). Keep large PDFs out of git.
- Figures: one folder per figure in `figures/`, with TikZ label overlays. See `blender.md` for the
  Blender rendering setup and style guide.
