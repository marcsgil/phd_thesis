"""Recompute the physics-driven parts of mode_converter.blend from common/beams.py.

Usage (from the thesis root), then re-render with render.py:
    blender -b figures/mode_converter/mode_converter.blend -P figures/mode_converter/update_slices.py

Updates, in place:
  * the transverse intensity textures (Slice_00 ... Slice_08) and their plane positions;
  * the width curves w_x(z), w_y(z) that shape the volumetric beam ("BeamVolume" material).
Coordinates follow the thesis: y up (Blender Z), x horizontal (Blender Y), z along the beam
(Blender X). Texture rows are y, columns x.
The volume's bounding mesh is left unchanged: it is 2x the beam size for the current
parameters, so large parameter changes may require rebuilding it.
"""
import math
import os
import sys

import bpy
import numpy as np

HERE = os.path.dirname(bpy.data.filepath)
sys.path.insert(0, os.path.join(HERE, "..", "common"))
sys.modules.pop("beams", None)   # Blender keeps modules cached between runs: always load the current file
import beams  # noqa: E402

# ---- figure parameters (Blender units per optical unit) ----
F = 3.0     # Blender units per focal length (longitudinal)
S = 0.42    # Blender units per input beam radius (transverse)
grid = beams.Grid(n=320, half_width=5.0, lambdabar=0.25)
field, L = beams.beijersbergen_converter(grid)
SLICE_Z = [-0.9, -0.4, 0.2, 0.45, 0.7, 0.95, 1.2, L + 0.4, L + 1.1]   # in units of f
Z0, Z1 = -1.1, L + 1.4                                                 # beam extent

scn = bpy.context.scene
scn["conv"] = dict(F=F, S=S, L=L, Z0=Z0, Z1=Z1)

# ---- slices ----
h = grid.half_width * S
for i, z in enumerate(SLICE_Z):
    name = f"Slice_{i:02d}"
    img = bpy.data.images[name]
    img.scale(grid.n, grid.n)
    img.pixels.foreach_set(beams.intensity_rgba(grid, field(z)).ravel())
    img.pack()
    me = bpy.data.objects[name].data
    for v, (yy, zz) in zip(me.vertices, [(-h, -h), (h, -h), (h, h), (-h, h)]):
        v.co = (z * F, yy, zz)

# ---- volumetric beam width curves ----
zs = np.linspace(Z0, Z1, 121)
ws = np.array([grid.moment_widths(field(z)) for z in zs])
Wm = float(ws.max())
nt = bpy.data.materials["BeamVolume"].node_tree
mr = next(n for n in nt.nodes if n.bl_idname == "ShaderNodeMapRange"
          and n.inputs["Value"].is_linked and n.inputs["Value"].links[0].from_node.bl_idname == "ShaderNodeSeparateXYZ")
mr.inputs["From Min"].default_value = Z0 * F
mr.inputs["From Max"].default_value = Z1 * F
for fc in (n for n in nt.nodes if n.bl_idname == "ShaderNodeFloatCurve"):
    vals = ws[:, 0] if fc.label == "wx" else ws[:, 1]
    cu = fc.mapping.curves[0]
    while len(cu.points) > 2:
        cu.points.remove(cu.points[1])
    ts = np.linspace(0, 1, len(vals))
    cu.points[0].location = (0, vals[0] / Wm)
    cu.points[1].location = (1, vals[-1] / Wm)
    for j in np.linspace(0, len(vals) - 1, 30).astype(int)[1:-1]:
        cu.points.new(float(ts[j]), float(vals[j] / Wm))
    fc.mapping.update()
    # the multiply node right after each curve scales it back to Blender units
    for link in fc.outputs[0].links:
        if link.to_node.bl_idname == "ShaderNodeMath" and link.to_node.operation == "MULTIPLY":
            link.to_node.inputs[1].default_value = Wm * S

bpy.ops.wm.save_mainfile()
print("Updated slices and beam curves; max moment width", Wm)
