# Blender figures: setup and style guide

## Running the Blender MCP

```
uv --directory $HOME/Blender/blender_mcp run blender-mcp --transport http --port 9191
```

Claude can only use the MCP if it is **registered in the Claude desktop app**
(Settings → Developer → Edit Config). Having the server running in a terminal is not enough.
Blender must be open with the MCP add-on connected.

## Look and feel

- **Merge with the paper.** Render with a transparent background (`film_transparent`, plus
  "transparent glass") and a *shadow-catcher* floor. The page's own white shows through, and
  only soft shadows remain. Don't use a grey studio backdrop.
- **Labels match the text.** Never render text into the image. Add labels as a TikZ overlay
  (`figures/<name>/<name>.tex`), so they use the document font at body size (`\normalsize`).
  The shared styles are in `figures/common/style.tex`. Include the image at about
  `0.93\linewidth` to leave room for labels at the edges.
- **Labels attach to objects.** Connect labels to the element they describe (lens, beam, ...)
  with thin grey guide lines. Write values in terms of the figure's parameters
  (e.g. q_in = −f/√2 + i(1+1/√2)f, L = √2 f), using the same form as the equations in the text.
  Label text is black.
- **Minimal.** Leave out anything that doesn't carry information: no axis triads, no lens
  mounts or posts (bulky holders looked like "an old TV"). Optics float, each with a soft shadow.
- **Glass:** clear with a light blue tint and slight volume absorption, so the edges show up on white.
- **No depth of field.** Schematics must be sharp everywhere.

## The beam

- **Strong and visible.** Draw the beam as a volumetric red glow (Principled Volume) whose
  cross-section follows the simulated widths w_x(z), w_y(z). Use a soft super-Gaussian edge
  that fades out at both ends. Avoid surface tubes: they show hard rims or a "disk" on the end
  facing the camera.
- **Transverse profiles are real physics**, computed from the thesis equations
  (`figures/common/beams.py`), never hand-drawn. Check the result numerically
  (e.g. the output is circular, the donut is azimuthally uniform).
- **Moderate sampling:** about 2 profiles before, 5 between and 2 after the optics. Fourteen
  was too many.
- **Profiles stay inside the beam:** crop each one softly at the local beam size.
- **Colour map:** the laser palette (red → orange → yellow) that fades to transparent.
  Avoid dark low-end colours (purple/black), which look like smudges on white.
- **Even brightness across each profile.** A real volume dims the far side of the slices. Render
  the glow and the optics/slices as **separate view layers** and composite the optics on top
  (see `figures/mode_converter/render.py`).

## Workflow

- **One folder per figure** in `figures/<name>/`: source (`.blend`), physics update script,
  `render.py`, the final committed PNG and the TikZ overlay. Add the figure to the table in
  `figures/README.md`.
- **Keep the repo clean.** Previews and intermediate renders go to `/tmp`, never the thesis
  folder. Only what's needed to reproduce the figure stays.
- **Render settings:** Cycles on GPU, "Standard" view transform (AgX washes out the colours),
  OpenImageDenoise. Previews at 50% / 64–128 samples; finals at 100% (2000×900) / 512 samples.
- `render_viewport_to_path` ignores the path you give it and writes to `/tmp`. Use
  `bpy.ops.render.render(write_still=True)` with `scene.render.filepath` instead.
- **Label positions:** project 3D anchor points with
  `bpy_extras.object_utils.world_to_camera_view` and convert them to fractions of the
  **cropped** image. If the camera or the crop changes, recompute them.
- **After a generated file changes** (overlay `.tex`, PNG): close or revert its editor tab
  before saving anything. Otherwise "Save All" writes the stale copy back. LaTeX Workshop
  doesn't notice changes to `\input` files, so rebuild manually (`latexmk -pdf main.tex`).
- Blender's `*.blend1` backups are git-ignored.
