"""Render figures/mode_converter/mode_converter.png from mode_converter.blend.

Usage (from the thesis root):
    blender -b figures/mode_converter/mode_converter.blend -P figures/mode_converter/render.py

The scene has two view layers that are rendered separately and composited:
  * "BeamGlow" - the volumetric beam only
  * "Optics"   - lenses, transverse intensity slices and the floor shadow catcher
The optics layer goes on top of the glow, so the slices are not dimmed by the volume.
The result is cropped to the content and written as a transparent PNG.
Labels are not part of the render; they live in mode_converter.tex (TikZ overlay).
"""
import os
import tempfile

import bpy
import numpy as np

HERE = os.path.dirname(bpy.data.filepath)
OUT = os.environ.get("MODE_CONVERTER_OUT", os.path.join(HERE, "mode_converter.png"))

# Crop box in pixels (left, top, right, bottom) of the 2000x900 render.
# mode_converter.tex places its labels relative to this crop, so keep them in sync.
CROP = (150, 40, 1700, 830)

scn = bpy.context.scene
scn.render.engine = "CYCLES"
scn.render.resolution_x, scn.render.resolution_y = 2000, 900
scn.render.resolution_percentage = 100
scn.render.film_transparent = True
scn.render.image_settings.file_format = "PNG"
scn.render.image_settings.color_mode = "RGBA"
scn.cycles.samples = 512
scn.cycles.use_denoising = True


def render_layer(name, path):
    for vl in scn.view_layers:
        vl.use = vl.name == name
    scn.render.filepath = path
    bpy.ops.render.render(write_still=True)


def load(path):
    im = bpy.data.images.load(path, check_existing=False)
    im.colorspace_settings.name = "Non-Color"
    a = np.array(im.pixels[:], dtype=np.float32).reshape(im.size[1], im.size[0], 4)
    bpy.data.images.remove(im)
    return a  # rows are bottom-to-top


with tempfile.TemporaryDirectory() as tmp:
    beam_png = os.path.join(tmp, "layer_beam.png")
    optics_png = os.path.join(tmp, "layer_optics.png")
    render_layer("BeamGlow", beam_png)
    render_layer("Optics", optics_png)
    for vl in scn.view_layers:
        vl.use = True
    B = load(beam_png)
    T = load(optics_png)

# Straight-alpha "over": optics on top of the beam glow
at, ab = T[..., 3:4], B[..., 3:4]
a = at + ab * (1 - at)
rgb = np.where(a > 1e-6, (T[..., :3] * at + B[..., :3] * ab * (1 - at)) / np.maximum(a, 1e-6), 0)
img = np.concatenate([rgb, a], -1)

# Crop (convert top-based rows to Blender's bottom-based rows)
H = img.shape[0]
l, t, r, b = CROP
img = np.ascontiguousarray(img[H - b:H - t, l:r])

out = bpy.data.images.new("mode_converter", img.shape[1], img.shape[0], alpha=True)
out.colorspace_settings.name = "Non-Color"
out.pixels.foreach_set(img.ravel())
out.filepath_raw = OUT
out.file_format = "PNG"
out.save()
bpy.data.images.remove(out)
print("Saved", OUT)
