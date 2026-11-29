# Figures

One folder per figure, named after what it shows (not after its chapter).
Each folder holds everything needed to reproduce that figure:

- the source (Blender scene, Python script, ...),
- the script that renders or generates the final asset,
- the final asset that `main.tex` includes (committed, so the thesis builds without Blender),
- an optional TikZ overlay `<name>.tex` with the labels, included with `\input{figures/<name>/<name>.tex}`.

Labels are never rendered into images: they go in the TikZ overlay, so they use the
document's font and size. Shared TikZ styles are in `common/style.tex` (loaded in the preamble).

`common/beams.py` holds the shared beam simulation (paraxial propagation, lenses,
the Beijersbergen converter) and the laser colour map, so all figures stay consistent.

| Folder | Contents | Reproduce |
|---|---|---|
| `paraxial_beam/` | `paraxial_beam.png` (envelope of a paraxial beam) | source not available |
| `mode_converter/` | Beijersbergen pi/2 converter, Blender render + TikZ labels | `blender -b figures/mode_converter/mode_converter.blend -P figures/mode_converter/render.py` (after physics changes, first run `update_slices.py` the same way) |
