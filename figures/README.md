# Figures

One folder per figure, named after what it shows (not after its chapter).
Each folder holds everything needed to reproduce that figure:

- the source (Blender scene, Python script, ...),
- the script that renders or generates the final asset,
- the final asset that `main.tex` includes (committed, so the thesis builds without Blender),
- an optional TikZ overlay `<name>.tex` with the labels, included with `\input{figures/<name>/<name>.tex}`.
  For 2D plots, the overlay is a pgfplots axis that places the heatmap with `\addplot graphics`
  and draws the curves from the same parameters as the simulation.

Labels are never rendered into images: they go in the TikZ overlay, so they use the
document's font and size. Shared TikZ styles are in `common/style.tex` (loaded in the preamble).

`common/beams.py` holds the shared beam simulation (paraxial propagation, lenses,
the Beijersbergen converter) and the laser colour map, so all figures stay consistent.

| Folder | Contents | Reproduce |
|---|---|---|
| `beam_moments/` | free propagation of centroid and width: intensity heatmap + pgfplots overlay (`beam_moments.tex`, reads the generated `params.tex`) | `python3 figures/beam_moments/make_heatmap.py` (also checks the moment laws numerically) |
| `mode_converter/` | Beijersbergen pi/2 converter, Blender render + TikZ labels | `blender -b figures/mode_converter/mode_converter.blend -P figures/mode_converter/render.py` (after physics changes, first run `update_slices.py` the same way) |
| `gaussian_beam/` | freely propagating Gaussian: intensity heatmap + pgfplots overlay with w(z), w_0, z_R, wavefronts (curvature exaggerated) and a Gouy-phase panel (`gaussian_beam.tex`, reads the generated `params.tex`) | `.venv/bin/python figures/gaussian_beam/make_heatmap.py` (also checks the closed form, Δx² = w²/4 and the Gouy phase numerically) |
