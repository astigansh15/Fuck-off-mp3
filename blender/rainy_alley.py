"""
Cinematic rainy night alley  -  pure Blender, nothing downloaded.

Everything is built from code: geometry, procedural materials (brick, plaster,
wet asphalt with animated ripples, rusty metal, wood...), lights, neon signs,
volumetric fog, particle rain, camera with depth of field and a slow dolly.

Needs Blender 3.4 or newer (tested design for 3.6 / 4.x). Cycles is used.

USAGE
-----
Inside Blender:   Scripting tab -> Open this file -> Run Script.
                  The scene is built; press Numpad-0 / F12 to render.

Headless (Steam Deck terminal):
    blender -b -P rainy_alley.py -- --still            # one frame -> rainy_alley.png
    blender -b -P rainy_alley.py -- --still --draft    # fast, small, noisy test
    blender -b -P rainy_alley.py -- --anim             # 10 s video -> rainy_alley.mp4
    blender -b -P rainy_alley.py -- --anim --vertical  # 1080x1920 for Reels/Shorts
    blender -b -P rainy_alley.py -- --save             # just write rainy_alley.blend

Other flags:  --out DIR   output folder (default: current folder)
              --seconds N length of the animation (default 10)
Build it in steps (each step adds to the one before):
    1 shapes      plain grey clay, neutral work light - check proportions
    2 colours     flat colour per material
    3 textures    procedural brick / plaster / asphalt / metal / wood, still dry
    4 wet         puddles, wet walls, glossy roughness, rain ripples
    5 lights      night world, neon, lamp, street glow, moonlight
    6 fog         volumetric haze (light beams)
    7 rain        falling rain streaks
    8 film        depth of field, motion blur, grade, bloom, dispersion
    blender -b -P rainy_alley.py -- --stage wet --still --draft    # stop at one step
    blender -b -P rainy_alley.py -- --all-stages --out steps       # draft still of every step
Without --stage everything (step 8) is built.
No music or sound is added.
"""

import bpy
import mathutils
import bmesh
import math
import os
import random
import sys

# --------------------------------------------------------------------------
# Settings you can change
# --------------------------------------------------------------------------
ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def arg_value(flag, default):
    if flag in ARGS:
        i = ARGS.index(flag)
        if i + 1 < len(ARGS):
            return ARGS[i + 1]
    return default


STAGES = ["shapes", "colours", "textures", "wet", "lights", "fog", "rain", "film"]


def parse_stage(v):
    v = str(v).lower()
    if v.isdigit():
        return max(1, min(len(STAGES), int(v)))
    if v in STAGES:
        return STAGES.index(v) + 1
    raise SystemExit("unknown stage %r, use 1-8 or one of %s" % (v, STAGES))


LEVEL = parse_stage(arg_value("--stage", len(STAGES)))
VERTICAL = "--vertical" in ARGS          # 9:16 for Reels / Shorts
DRAFT = "--draft" in ARGS                # quick low-quality preview
SECONDS = float(arg_value("--seconds", 10))
FPS = 24
OUT_DIR = os.path.abspath(arg_value("--out", os.getcwd()))
SEED = 7

ALLEY_W = 4.4        # width between the walls (m)
ALLEY_L = 36.0       # length (m)
WALL_H = 15.0        # building height (m)
Y_NEAR = 17.0        # y of the near end (camera side)
Y_FAR = Y_NEAR - ALLEY_L

LIGHT_SCALE = 1.0    # multiply every light if the picture is too dark / bright
RAIN_WIND = 1.4     # sideways wind speed in m/s (0 = straight down, ~9 deg lean at 1.4)
RAIN_ALIVE = 7000    # raindrops alive at the same moment
FOG_DENSITY = 0.018  # volumetric haze, raise for a mistier look
ADD_FIGURE = True    # lone silhouette with an umbrella

random.seed(SEED)
scene = bpy.context.scene


# --------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------
def put(ob, coll=None):
    (coll or bpy.context.scene.collection).objects.link(ob)
    return ob


def rgba(c):
    c = tuple(c)
    return c + (1.0,) if len(c) == 3 else c


def new_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    return m, nt


def node(nt, idname, loc=(0, 0), **props):
    n = nt.nodes.new(idname)
    n.location = loc
    for k, v in props.items():
        setattr(n, k, v)
    return n


def setv(nt, sock, v):
    """Set a socket to a value, or link another socket into it."""
    if isinstance(v, bpy.types.NodeSocket):
        nt.links.new(v, sock)
        return
    if sock.type == "RGBA":
        if isinstance(v, (int, float)):
            v = (v, v, v, 1.0)
        else:
            v = rgba(v)
    sock.default_value = v


def mixc(nt, fac, a, b, blend="MIX"):
    n = node(nt, "ShaderNodeMixRGB", blend_type=blend)
    setv(nt, n.inputs[0], fac)
    setv(nt, n.inputs[1], a)
    setv(nt, n.inputs[2], b)
    return n.outputs[0]


def maths(nt, op, a, b=None, clamp=False):
    n = node(nt, "ShaderNodeMath", operation=op)
    n.use_clamp = clamp
    setv(nt, n.inputs[0], a)
    if b is not None:
        setv(nt, n.inputs[1], b)
    return n.outputs[0]


def ramp(nt, fac, stops):
    r = node(nt, "ShaderNodeValToRGB")
    el = r.color_ramp.elements
    el[0].position, el[0].color = stops[0][0], rgba(stops[0][1])
    el[1].position, el[1].color = stops[-1][0], rgba(stops[-1][1])
    for pos, col in stops[1:-1]:
        e = el.new(pos)
        e.color = rgba(col)
    setv(nt, r.inputs["Fac"], fac)
    return r.outputs["Color"]


def noise(nt, vec, scale, detail=4.0, rough=0.5, dims="3D", w=None):
    n = node(nt, "ShaderNodeTexNoise", noise_dimensions=dims)
    setv(nt, n.inputs["Vector"], vec)
    setv(nt, n.inputs["Scale"], scale)
    setv(nt, n.inputs["Detail"], detail)
    setv(nt, n.inputs["Roughness"], rough)
    if w is not None:
        setv(nt, n.inputs["W"], w)
    return n.outputs["Fac"]


def scaled(nt, vec, sx, sy, sz):
    m = node(nt, "ShaderNodeMapping")
    m.inputs["Scale"].default_value = (sx, sy, sz)
    nt.links.new(vec, m.inputs["Vector"])
    return m.outputs["Vector"]


def bump(nt, height, strength=1.0, dist=0.02):
    b = node(nt, "ShaderNodeBump")
    setv(nt, b.inputs["Height"], height)
    setv(nt, b.inputs["Strength"], strength)
    setv(nt, b.inputs["Distance"], dist)
    return b.outputs["Normal"]


def meter_coords(nt, w, h):
    """UV coordinates scaled to metres (plane sized w x h)."""
    tc = node(nt, "ShaderNodeTexCoord")
    mp = node(nt, "ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (w, h, 1.0)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    return mp.outputs["Vector"]


def obj_coords(nt):
    return node(nt, "ShaderNodeTexCoord").outputs["Object"]


def finish_principled(nt, color, rough, normal=None, metallic=0.0):
    out = node(nt, "ShaderNodeOutputMaterial")
    bsdf = node(nt, "ShaderNodeBsdfPrincipled")
    setv(nt, bsdf.inputs["Base Color"], color)
    setv(nt, bsdf.inputs["Roughness"], rough)
    setv(nt, bsdf.inputs["Metallic"], metallic)
    if normal is not None:
        nt.links.new(normal, bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return out


# --------------------------------------------------------------------------
# Materials
# --------------------------------------------------------------------------
def mat_wet_asphalt(w, h):
    m, nt = new_mat("WetAsphalt")
    pos = meter_coords(nt, w, h)

    # Where the puddles are
    p1 = noise(nt, pos, 0.55, 4, 0.55)
    p2 = noise(nt, scaled(nt, pos, 1.0, 0.45, 1.0), 0.18, 2, 0.5)
    puddle = ramp(nt, maths(nt, "ADD", p1, maths(nt, "MULTIPLY", p2, 0.35)),
                  [(0.50, (0, 0, 0)), (0.60, (1, 1, 1))])
    if LEVEL < 4:          # step 4 introduces the wet look
        puddle = 0.0

    # Fine asphalt grain
    grain = noise(nt, pos, 110.0, 8, 0.65)
    stones = node(nt, "ShaderNodeTexVoronoi")
    stones.inputs["Scale"].default_value = 160.0
    nt.links.new(pos, stones.inputs["Vector"])
    base = ramp(nt, grain, [(0.30, (0.020, 0.021, 0.024)),
                            (0.70, (0.075, 0.075, 0.08))])
    base = mixc(nt, puddle, base, (0.006, 0.007, 0.009))

    # Roughness: dull asphalt -> mirror in puddles
    rough_dry = ramp(nt, noise(nt, pos, 2.0, 3, 0.5),
                     [(0.3, (0.55, 0.55, 0.55)), (0.7, (0.90, 0.90, 0.90))])
    rough = mixc(nt, puddle, rough_dry, 0.025)

    # Ripples from the rain: animated 4D voronoi rings, only inside puddles
    vor = node(nt, "ShaderNodeTexVoronoi", voronoi_dimensions="4D")
    vor.inputs["Scale"].default_value = 16.0
    nt.links.new(pos, vor.inputs["Vector"])
    drv = vor.inputs["W"].driver_add("default_value")
    drv.driver.type = "SCRIPTED"
    drv.driver.expression = "frame * 0.11"
    d = vor.outputs["Distance"]
    rings = maths(nt, "SINE", maths(nt, "MULTIPLY", d, 38.0))
    fade = maths(nt, "SUBTRACT", 1.0, maths(nt, "MULTIPLY", d, 1.6), clamp=True)
    ripple = maths(nt, "MULTIPLY", maths(nt, "MULTIPLY", rings, fade), puddle)
    dry = maths(nt, "MULTIPLY", stones.outputs["Distance"],
                maths(nt, "SUBTRACT", 1.0, puddle))
    height = maths(nt, "ADD", maths(nt, "MULTIPLY", ripple, 0.25),
                   maths(nt, "MULTIPLY", dry, 0.6))
    nrm = bump(nt, height, 1.0, 0.015)

    finish_principled(nt, base, rough, nrm)
    return m


def wall_streaks(nt, pos, w, h):
    """Wetness mask for walls: vertical rain streaks plus damp near the ground."""
    if LEVEL < 4:
        return 0.0
    streak_n = noise(nt, scaled(nt, pos, 2.2, 0.16, 1.0), 1.0, 5, 0.6)
    streak = ramp(nt, streak_n, [(0.42, (0, 0, 0)), (0.68, (1, 1, 1))])
    sep = node(nt, "ShaderNodeSeparateXYZ")
    nt.links.new(pos, sep.inputs["Vector"])
    height_m = sep.outputs["Y"]
    damp = node(nt, "ShaderNodeMapRange")
    setv(nt, damp.inputs["Value"], height_m)
    damp.inputs["From Min"].default_value = 0.2
    damp.inputs["From Max"].default_value = 4.0
    damp.inputs["To Min"].default_value = 1.0
    damp.inputs["To Max"].default_value = 0.0
    damp.clamp = True
    wet = maths(nt, "MAXIMUM", maths(nt, "MULTIPLY", streak, 0.75),
                damp.outputs["Result"])
    return wet


def mat_brick(w, h, c1, c2, mortar):
    m, nt = new_mat("Brick")
    pos = meter_coords(nt, w, h)
    brick = node(nt, "ShaderNodeTexBrick", offset=0.5, offset_frequency=2, squash=1.0)
    brick.inputs["Color1"].default_value = rgba(c1)
    brick.inputs["Color2"].default_value = rgba(c2)
    brick.inputs["Mortar"].default_value = rgba(mortar)
    brick.inputs["Scale"].default_value = 1.0
    brick.inputs["Mortar Size"].default_value = 0.012
    brick.inputs["Mortar Smooth"].default_value = 0.15
    brick.inputs["Brick Width"].default_value = 0.22
    brick.inputs["Row Height"].default_value = 0.075
    nt.links.new(pos, brick.inputs["Vector"])

    var = ramp(nt, noise(nt, pos, 1.3, 3, 0.5), [(0.3, (0.55, 0.55, 0.55)), (0.7, (1, 1, 1))])
    col = mixc(nt, 1.0, brick.outputs["Color"], var, "MULTIPLY")
    wet = wall_streaks(nt, pos, w, h)
    col = mixc(nt, maths(nt, "MULTIPLY", wet, 0.8), col, (0.012, 0.013, 0.016))
    rough = mixc(nt, wet, 0.88, 0.22)
    bh = maths(nt, "MULTIPLY", brick.outputs["Fac"], 1.0)
    fine = noise(nt, pos, 60.0, 6, 0.6)
    nrm = bump(nt, maths(nt, "ADD", bh, maths(nt, "MULTIPLY", fine, 0.35)), 0.9, 0.02)
    finish_principled(nt, col, rough, nrm)
    return m


def mat_plaster(w, h, color):
    m, nt = new_mat("Plaster")
    pos = meter_coords(nt, w, h)
    blotch = ramp(nt, noise(nt, pos, 0.8, 6, 0.55), [(0.3, (0.55, 0.55, 0.55)), (0.75, (1.05, 1.05, 1.05))])
    col = mixc(nt, 1.0, color, blotch, "MULTIPLY")
    # flaking patches showing darker concrete
    flake_n = noise(nt, pos, 2.4, 5, 0.6)
    flake = ramp(nt, flake_n, [(0.60, (0, 0, 0)), (0.64, (1, 1, 1))])
    col = mixc(nt, flake, col, (0.05, 0.05, 0.055))
    wet = wall_streaks(nt, pos, w, h)
    col = mixc(nt, maths(nt, "MULTIPLY", wet, 0.85), col, (0.01, 0.012, 0.014))
    rough = mixc(nt, wet, 0.8, 0.2)
    fine = noise(nt, pos, 90.0, 6, 0.6)
    nrm = bump(nt, maths(nt, "ADD", fine, maths(nt, "MULTIPLY", flake, -0.6)), 0.5, 0.01)
    finish_principled(nt, col, rough, nrm)
    return m


def mat_concrete(name="Concrete", color=(0.12, 0.12, 0.13)):
    m, nt = new_mat(name)
    pos = obj_coords(nt)
    v = ramp(nt, noise(nt, pos, 6.0, 6, 0.6), [(0.3, (0.6, 0.6, 0.6)), (0.7, (1.1, 1.1, 1.1))])
    col = mixc(nt, 1.0, color, v, "MULTIPLY")
    nrm = bump(nt, noise(nt, pos, 70.0, 5, 0.6), 0.4, 0.01)
    finish_principled(nt, col, 0.75, nrm)
    return m


def mat_metal(name, color, rough=0.45, rust=0.5, metallic=0.9):
    m, nt = new_mat(name)
    pos = obj_coords(nt)
    mask = ramp(nt, noise(nt, pos, 5.0, 6, 0.65), [(0.45, (0, 0, 0)), (0.7, (1, 1, 1))])
    mask = maths(nt, "MULTIPLY", mask, rust)
    col = mixc(nt, mask, color, (0.20, 0.07, 0.025))
    met = maths(nt, "SUBTRACT", metallic, maths(nt, "MULTIPLY", mask, 0.8), clamp=True)
    r = mixc(nt, mask, rough, 0.85)
    nrm = bump(nt, noise(nt, pos, 45.0, 6, 0.6), 0.25, 0.005)
    finish_principled(nt, col, r, nrm, met)
    return m


def mat_plain(name, color, rough, metallic=0.0, bump_scale=0.0):
    m, nt = new_mat(name)
    nrm = None
    if bump_scale:
        nrm = bump(nt, noise(nt, obj_coords(nt), bump_scale, 5, 0.6), 0.3, 0.005)
    finish_principled(nt, color, rough, nrm, metallic)
    return m


def mat_wood(name="Wood", color=(0.12, 0.065, 0.03)):
    m, nt = new_mat(name)
    pos = scaled(nt, obj_coords(nt), 1.0, 1.0, 14.0)
    g = ramp(nt, noise(nt, pos, 9.0, 6, 0.6), [(0.3, (0.5, 0.5, 0.5)), (0.7, (1.2, 1.2, 1.2))])
    col = mixc(nt, 1.0, color, g, "MULTIPLY")
    nrm = bump(nt, noise(nt, pos, 30.0, 5, 0.6), 0.4, 0.004)
    finish_principled(nt, col, 0.7, nrm)
    return m


def mat_glass_dark():
    m, nt = new_mat("WindowGlass")
    finish_principled(nt, (0.01, 0.012, 0.016), 0.04)
    return m


def mat_emission(name, color, strength):
    m, nt = new_mat(name)
    out = node(nt, "ShaderNodeOutputMaterial")
    em = node(nt, "ShaderNodeEmission")
    em.inputs["Color"].default_value = rgba(color)
    em.inputs["Strength"].default_value = strength
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return m


def mat_street_glow():
    """Warm lit street at the far end: bright near the ground, fading upward."""
    m, nt = new_mat("StreetGlow")
    out = node(nt, "ShaderNodeOutputMaterial")
    em = node(nt, "ShaderNodeEmission")
    tc = node(nt, "ShaderNodeTexCoord")
    sep = node(nt, "ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["UV"], sep.inputs["Vector"])
    inv = maths(nt, "SUBTRACT", 1.0, sep.outputs["Y"], clamp=True)
    s = maths(nt, "ADD", maths(nt, "MULTIPLY", maths(nt, "POWER", inv, 4.0), 9.0), 0.1)
    em.inputs["Color"].default_value = rgba((1.0, 0.55, 0.22))
    nt.links.new(s, em.inputs["Strength"])
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return m


def mat_rain():
    m, nt = new_mat("RainStreak")
    out = node(nt, "ShaderNodeOutputMaterial")
    tr = node(nt, "ShaderNodeBsdfTransparent")
    em = node(nt, "ShaderNodeEmission")
    em.inputs["Color"].default_value = rgba((0.75, 0.85, 1.0))
    em.inputs["Strength"].default_value = 3.0
    mix = node(nt, "ShaderNodeMixShader")
    # Fade at both ends: 0 at the tips, brightest in the middle of the streak.
    # "Generated" z runs 0..1 along the drop's own length.
    tc = node(nt, "ShaderNodeTexCoord")
    sep = node(nt, "ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])
    fade = maths(nt, "SINE", maths(nt, "MULTIPLY", sep.outputs["Z"], math.pi), clamp=True)
    fade = maths(nt, "POWER", fade, 1.5)
    nt.links.new(maths(nt, "MULTIPLY", fade, 0.35), mix.inputs["Fac"])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    return m


def mat_fog():
    m, nt = new_mat("AlleyFog")
    out = node(nt, "ShaderNodeOutputMaterial")
    vol = node(nt, "ShaderNodeVolumePrincipled")
    vol.inputs["Density"].default_value = FOG_DENSITY
    vol.inputs["Anisotropy"].default_value = 0.45
    vol.inputs["Color"].default_value = (0.75, 0.82, 1.0, 1.0)
    nt.links.new(vol.outputs["Volume"], out.inputs["Volume"])
    return m


# --------------------------------------------------------------------------
# Geometry helpers
# --------------------------------------------------------------------------
def box(name, dims, loc, mat=None, rot=(0, 0, 0), bevel=0.012):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= dims[0]
        v.co.y *= dims[1]
        v.co.z *= dims[2]
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = put(bpy.data.objects.new(name, me))
    ob.location = loc
    ob.rotation_euler = rot
    if mat:
        me.materials.append(mat)
    if bevel:
        b = ob.modifiers.new("Bevel", "BEVEL")
        b.width = bevel
        b.segments = 2
        b.limit_method = "ANGLE"
    return ob


def cylinder(name, radius, depth, loc, mat=None, rot=(0, 0, 0), segs=24,
             radius2=None, smooth=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=segs, radius1=radius,
                          radius2=radius if radius2 is None else radius2,
                          depth=depth)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    ob = put(bpy.data.objects.new(name, me))
    ob.location = loc
    ob.rotation_euler = rot
    if mat:
        me.materials.append(mat)
    return ob


def sphere(name, scale, loc, mat=None, segs=24, rings=16):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=rings, radius=1.0)
    for v in bm.verts:
        v.co.x *= scale[0]
        v.co.y *= scale[1]
        v.co.z *= scale[2]
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    ob = put(bpy.data.objects.new(name, me))
    ob.location = loc
    if mat:
        me.materials.append(mat)
    return ob


def plane(name, w, h, loc, rot, mat):
    """Single quad of size w x h with 0..1 UVs."""
    me = bpy.data.meshes.new(name)
    hw, hh = w / 2.0, h / 2.0
    me.from_pydata([(-hw, -hh, 0), (hw, -hh, 0), (hw, hh, 0), (-hw, hh, 0)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name="UVMap")
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        uv.data[i].uv = c
    me.update()
    me.materials.append(mat)
    ob = put(bpy.data.objects.new(name, me))
    ob.location = loc
    ob.rotation_euler = rot
    return ob


def neon_text(name, body, size, loc, rot, mat):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = body
    cu.size = size
    cu.extrude = 0.025
    cu.bevel_depth = 0.008
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    cu.materials.append(mat)
    ob = put(bpy.data.objects.new(name, cu))
    ob.location = loc
    ob.rotation_euler = rot
    return ob


def add_light(name, kind, loc, rot, energy, color, **props):
    if LEVEL < 5:           # real lights arrive in step 5
        return None
    ld = bpy.data.lights.new(name, kind)
    ld.energy = energy * LIGHT_SCALE
    ld.color = color
    for k, v in props.items():
        setattr(ld, k, v)
    ob = put(bpy.data.objects.new(name, ld))
    ob.location = loc
    ob.rotation_euler = rot
    ob.visible_camera = False      # never show the lamp shape itself
    return ob


def flicker(light_obj, base, amount):
    """Gentle electrical shimmer, driven by the frame number (no python needed)."""
    if light_obj is None:
        return
    base *= LIGHT_SCALE
    d = light_obj.data.driver_add("energy")
    d.driver.type = "SCRIPTED"
    d.driver.expression = "%f*(1-%f+%f*sin(frame*1.3)*sin(frame*0.47+1.0))" % (base, amount, amount)


R90 = math.radians(90)
FACE_PLUS_X = (R90, 0, R90)     # a flat object that faces +x (left wall, into the alley)
FACE_MINUS_X = (R90, 0, -R90)   # faces -x (right wall)
XL = -ALLEY_W / 2               # left wall plane
XR = ALLEY_W / 2                # right wall plane


# --------------------------------------------------------------------------
# Scene building
# --------------------------------------------------------------------------
def clear_scene():
    """Empty the current file without touching the user's open text blocks."""
    for coll in (bpy.data.objects, bpy.data.meshes, bpy.data.curves, bpy.data.materials,
                 bpy.data.lights, bpy.data.cameras, bpy.data.particles,
                 bpy.data.collections, bpy.data.worlds):
        for item in list(coll):
            coll.remove(item)


def build_world():
    w = bpy.data.worlds.new("NightSky")
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    if LEVEL >= 5:
        bg.inputs["Color"].default_value = (0.010, 0.016, 0.034, 1.0)
        bg.inputs["Strength"].default_value = 1.0
    else:   # neutral grey studio light for steps 1-4
        bg.inputs["Color"].default_value = (0.55, 0.56, 0.58, 1.0)
        bg.inputs["Strength"].default_value = 1.0
    scene.world = w


def build_work_light():
    """Plain daylight so shapes / colours / textures can be judged (steps 1-4)."""
    ld = bpy.data.lights.new("WorkSun", "SUN")
    ld.energy = 3.0
    ld.angle = math.radians(5)
    ob = put(bpy.data.objects.new("WorkSun", ld))
    ob.rotation_euler = (math.radians(20), math.radians(8), math.radians(15))


# Flat colour per material for step 2 (names without the .001 suffix)
FLAT_COLOURS = {
    "WetAsphalt": (0.05, 0.05, 0.055), "Brick": (0.14, 0.045, 0.03),
    "Plaster": (0.10, 0.14, 0.13), "Concrete": (0.12, 0.12, 0.13),
    "Ledge": (0.09, 0.09, 0.095), "Step": (0.12, 0.12, 0.13),
    "WinFrame": (0.012, 0.012, 0.014), "WindowGlass": (0.01, 0.012, 0.016),
    "FireEscape": (0.025, 0.027, 0.03), "Dumpster": (0.02, 0.07, 0.04),
    "Bag": (0.012, 0.012, 0.014), "Cardboard": (0.16, 0.10, 0.055),
    "Wood": (0.12, 0.065, 0.03), "Drum": (0.18, 0.025, 0.02),
    "Pipe": (0.06, 0.06, 0.065), "Rubber": (0.008, 0.008, 0.009),
    "ACUnit": (0.07, 0.07, 0.075), "Door": (0.03, 0.06, 0.045),
    "LampMetal": (0.02, 0.02, 0.022), "SignBoard": (0.01, 0.01, 0.012),
    "Coat": (0.006, 0.006, 0.007), "Cable": (0.005, 0.005, 0.006),
    "EmitterDummy": (0, 0, 0),
}
FLAT_GLOWS = {
    "WinWarm": (1.0, 0.55, 0.2), "WinTV": (0.3, 0.5, 1.0), "WinGreen": (0.5, 0.9, 0.5),
    "Bulb": (1.0, 0.65, 0.3), "NeonRed": (1.0, 0.04, 0.06), "NeonCyan": (0.1, 0.9, 1.0),
    "ExitGreen": (0.1, 1.0, 0.25), "StreetGlow": (1.0, 0.55, 0.22),
}


def simplify_materials():
    """Steps 1 and 2: swap every material for plain grey clay or a flat colour."""
    cache = {}

    def flat(key):
        if key in cache:
            return cache[key]
        if LEVEL == 1:
            m = mat_plain("Clay", (0.45, 0.45, 0.45), 0.8)
        elif key in FLAT_GLOWS:
            m = mat_emission("Flat_" + key, FLAT_GLOWS[key], 1.2)
        else:
            m = mat_plain("Flat_" + key, FLAT_COLOURS.get(key, (0.1, 0.1, 0.1)), 0.7)
        cache[key] = m
        return m

    for ob in bpy.data.objects:
        data = getattr(ob, "data", None)
        if data is None or not hasattr(data, "materials"):
            continue
        for i, m in enumerate(list(data.materials)):
            if m is None:
                continue
            key = m.name.rsplit(".", 1)[0] if m.name.rsplit(".", 1)[-1].isdigit() else m.name
            data.materials[i] = flat(key if LEVEL > 1 else "clay")


def build_shell():
    cy_mid = (Y_NEAR + Y_FAR) / 2.0
    # Ground
    plane("Ground", ALLEY_W + 0.02, ALLEY_L + 1.0, (0, cy_mid, 0), (0, 0, 0),
          mat_wet_asphalt(ALLEY_W, ALLEY_L + 1.0))
    # Walls
    plane("WallLeft", ALLEY_L, WALL_H, (XL, cy_mid, WALL_H / 2), FACE_PLUS_X,
          mat_brick(ALLEY_L, WALL_H, (0.17, 0.05, 0.035), (0.11, 0.035, 0.03), (0.07, 0.07, 0.07)))
    plane("WallRight", ALLEY_L, WALL_H, (XR, cy_mid, WALL_H / 2), FACE_MINUS_X,
          mat_plaster(ALLEY_L, WALL_H, (0.10, 0.14, 0.13)))
    # Back wall behind the camera so no light leaks in
    plane("WallBehind", ALLEY_W, WALL_H, (0, Y_NEAR + 0.5, WALL_H / 2), (R90, 0, 0),
          mat_concrete())
    # Street glow at the far end (an out-of-focus lit street)
    plane("StreetGlow", ALLEY_W, WALL_H, (0, Y_FAR, WALL_H / 2), (R90, 0, 0), mat_street_glow())
    # Cornice ledges give the walls some relief
    conc = mat_concrete("Ledge", (0.09, 0.09, 0.095))
    for z in (6.3, 10.9):
        box("LedgeL%.0f" % z, (0.35, ALLEY_L, 0.18), (XL + 0.17, cy_mid, z), conc)
        box("LedgeR%.0f" % z, (0.35, ALLEY_L, 0.18), (XR - 0.17, cy_mid, z), conc)
    # Curb strips along both walls
    box("CurbL", (0.25, ALLEY_L, 0.10), (XL + 0.125, cy_mid, 0.05), conc)
    box("CurbR", (0.25, ALLEY_L, 0.10), (XR - 0.125, cy_mid, 0.05), conc)


def build_windows():
    glass_dark = mat_glass_dark()
    frame = mat_plain("WinFrame", (0.012, 0.012, 0.014), 0.5, 0.2)
    lit = [mat_emission("WinWarm", (1.0, 0.55, 0.2), 4.0),
           mat_emission("WinTV", (0.3, 0.5, 1.0), 3.0),
           mat_emission("WinGreen", (0.5, 0.9, 0.5), 2.5)]
    ys = [Y_NEAR - 3.5 - i * 3.3 for i in range(9)]
    for side, wall_x, sgn, rot in (("L", XL, 1, FACE_PLUS_X), ("R", XR, -1, FACE_MINUS_X)):
        for row, z in enumerate((3.2, 8.2, 12.6)):
            for y in ys:
                y += random.uniform(-0.25, 0.25)
                # skip the places taken by the fire escape / door
                if side == "L" and z < 5 and -15.5 < y < -9:
                    continue
                if side == "R" and z < 5 and -7.6 < y < -4.4:
                    continue
                bx = wall_x + sgn * 0.045
                box("WinFrame", (0.09, 1.15, 1.75), (bx, y, z), frame, bevel=0.01)
                if random.random() < 0.18:
                    gm = random.choice(lit)
                else:
                    gm = glass_dark
                box("WinGlass", (0.03, 0.95, 1.55), (wall_x + sgn * 0.095, y, z), gm, bevel=0)
                box("WinSill", (0.2, 1.3, 0.07), (wall_x + sgn * 0.1, y, z - 0.9), frame, bevel=0.01)


def build_fire_escape():
    steel = mat_metal("FireEscape", (0.025, 0.027, 0.03), 0.55, 0.55, 0.85)
    cx = XL + 0.6
    zs = [4.5, 8.5, 12.5]
    plat_y = [(-8.0, -4.0), (0.0, 4.0), (8.0, 12.0)]
    for (y0, y1), z in zip(plat_y, zs):
        cy = (y0 + y1) / 2
        box("Platform", (1.1, y1 - y0, 0.06), (cx, cy, z), steel, bevel=0.01)
        # rails
        box("RailOuter", (0.04, y1 - y0, 0.04), (cx + 0.53, cy, z + 1.0), steel, bevel=0)
        box("RailMid", (0.03, y1 - y0, 0.03), (cx + 0.53, cy, z + 0.5), steel, bevel=0)
        for i in range(int((y1 - y0) / 0.8) + 1):
            box("Post", (0.04, 0.04, 1.0), (cx + 0.53, y0 + i * 0.8, z + 0.5), steel, bevel=0)
    # Two long diagonal stairs
    for (ya, za, zb) in ((-4.0, zs[0], zs[1]), (4.0, zs[1], zs[2])):
        run, rise = 4.0, zb - za
        ang = math.atan2(rise, run)
        n = 16
        for i in range(n):
            t = (i + 0.5) / n
            box("Tread", (0.9, run / n * 0.9, 0.035),
                (cx, ya + run * t, za + rise * t), steel, bevel=0)
        L = math.hypot(run, rise)
        for dx in (-0.46, 0.46):
            box("Stringer", (0.05, L, 0.18), (cx + dx, ya + run / 2, za + rise / 2),
                steel, rot=(ang, 0, 0), bevel=0)
        # stair handrail
        box("StairRail", (0.04, L, 0.04), (cx + 0.53, ya + run / 2, za + rise / 2 + 1.0),
            steel, rot=(ang, 0, 0), bevel=0)
    # Drop ladder
    for dx in (-0.2, 0.2):
        box("LadderRail", (0.03, 0.03, 2.4), (cx + dx, -8.0, 3.3), steel, bevel=0)
    for i in range(9):
        box("Rung", (0.4, 0.025, 0.025), (cx, -8.0, 2.3 + i * 0.27), steel, bevel=0)


def build_props():
    dumpster_mat = mat_metal("Dumpster", (0.02, 0.07, 0.04), 0.5, 0.35, 0.7)
    dark_plastic = mat_plain("Bag", (0.012, 0.012, 0.014), 0.2, 0.0, 120.0)
    cardboard = mat_plain("Cardboard", (0.16, 0.10, 0.055), 0.9, 0.0, 40.0)
    wood = mat_wood()
    drum = mat_metal("Drum", (0.18, 0.025, 0.02), 0.4, 0.45, 0.8)
    pipe_mat = mat_metal("Pipe", (0.06, 0.06, 0.065), 0.5, 0.6, 0.85)
    rubber = mat_plain("Rubber", (0.008, 0.008, 0.009), 0.4)

    # Dumpster on the right with its lid propped open
    dx, dy = XR - 0.75, 4.5
    box("Dumpster", (1.1, 2.0, 1.15), (dx, dy, 0.62), dumpster_mat, bevel=0.03)
    box("DumpsterLid", (1.1, 1.0, 0.06), (dx, dy - 0.95, 1.55), dumpster_mat,
        rot=(math.radians(-62), 0, 0), bevel=0.02)
    for sy in (-0.8, 0.8):
        cylinder("Wheel", 0.1, 0.06, (dx + 0.45, dy + sy, 0.1), rubber, rot=(0, R90, 0), segs=16)
    # Bin bags piled beside it
    for i in range(7):
        s = random.uniform(0.7, 1.1)
        sphere("Bag", (0.34 * s, 0.30 * s, 0.26 * s),
               (dx - 0.1 + random.uniform(-0.55, 0.45), dy + 1.6 + random.uniform(-0.2, 1.3),
                0.22 * s + random.choice((0, 0, 0.35))), dark_plastic)
    # Crates and boxes on the left
    cy = 9.0
    for i, (ox, oy, oz) in enumerate(((0.0, 0.0, 0), (0.0, 0.95, 0), (0.05, 0.45, 0.5))):
        box("Crate", (0.8, 0.9, 0.5), (XL + 0.55 + ox, cy + oy, 0.30 + oz), wood,
            rot=(0, 0, random.uniform(-0.1, 0.1)), bevel=0.015)
    for i in range(3):
        box("CardboardBox", (0.5, 0.4, 0.35), (XL + 0.5, 6.5 + i * 0.55, 0.19), cardboard,
            rot=(0, 0, random.uniform(-0.3, 0.3)), bevel=0.01)
    # Oil drums
    for (x, y) in ((XR - 0.45, -2.0), (XR - 0.5, -2.8), (XR - 0.45, -7.5)):
        cylinder("Drum", 0.29, 0.88, (x, y, 0.44), drum, segs=28)
        for z in (0.2, 0.44, 0.68):
            cylinder("DrumRib", 0.305, 0.03, (x, y, z), drum, segs=28)
    # Trash can with lid
    cylinder("Can", 0.28, 0.75, (XL + 0.45, -1.2, 0.375), pipe_mat, segs=24, radius2=0.33)
    cylinder("CanLid", 0.35, 0.04, (XL + 0.45, -1.2, 0.77), pipe_mat, segs=24)
    # Manhole cover with a few grooves
    mh = cylinder("Manhole", 0.42, 0.03, (0.35, -3.0, 0.012), pipe_mat, segs=40)
    for i in range(-2, 3):
        box("Groove", (0.7, 0.018, 0.01), (0.35, -3.0 + i * 0.12, 0.03), rubber, bevel=0)
    # Pipes on the walls
    for (x, y, r) in ((XR - 0.1, 8.0, 0.09), (XR - 0.1, -9.5, 0.12), (XL + 0.1, 12.5, 0.07)):
        cylinder("DrainPipe", r, WALL_H, (x, y, WALL_H / 2), pipe_mat, segs=20)
        for z in (2.0, 5.0, 8.0, 11.0, 14.0):
            cylinder("PipeClamp", r * 1.3, 0.05, (x, y, z), pipe_mat, segs=20)
    cylinder("HorizPipe", 0.07, ALLEY_L - 6, (XR - 0.3, -1.0, 6.9), pipe_mat,
             rot=(R90, 0, 0), segs=20)
    cylinder("HorizPipe2", 0.1, ALLEY_L - 8, (XL + 0.25, 2.0, 10.0), pipe_mat,
             rot=(R90, 0, 0), segs=20)
    # AC units on the right wall
    for (y, z) in ((-5.0, 5.5), (10.5, 9.4), (-14.5, 8.0)):
        box("AC", (0.55, 0.95, 0.6), (XR - 0.3, y, z), mat_plain("ACUnit", (0.07, 0.07, 0.075), 0.5, 0.2),
            bevel=0.03)
        cylinder("ACFan", 0.24, 0.03, (XR - 0.6, y, z), rubber, rot=(0, R90, 0), segs=24)
    # Door with a small canopy
    door = mat_metal("Door", (0.03, 0.06, 0.045), 0.5, 0.35, 0.7)
    box("Door", (0.12, 1.1, 2.15), (XL + 0.06, -10.5, 1.08), door, bevel=0.015)
    box("DoorStep", (0.5, 1.4, 0.12), (XL + 0.25, -10.5, 0.06), mat_concrete("Step"), bevel=0.01)
    box("Canopy", (0.7, 1.5, 0.05), (XL + 0.35, -10.5, 2.55), pipe_mat, rot=(0, math.radians(8), 0), bevel=0.01)
    box("DoorBox", (0.05, 0.14, 0.14), (XL + 0.03, -9.7, 1.2), rubber, bevel=0.01)


def build_cables():
    rubber = mat_plain("Cable", (0.005, 0.005, 0.006), 0.45)
    for i, (y, z, sag) in enumerate(((11.5, 9.0, 0.55), (6.0, 11.5, 0.7), (1.0, 8.2, 0.5),
                                       (-4.5, 12.2, 0.8), (-9.0, 9.6, 0.5), (-13.0, 11.0, 0.65))):
        for j in range(2):
            cu = bpy.data.curves.new("Cable%d_%d" % (i, j), "CURVE")
            cu.dimensions = "3D"
            cu.bevel_depth = 0.014
            cu.bevel_resolution = 2
            sp = cu.splines.new("POLY")
            n = 24
            sp.points.add(n - 1)
            for k in range(n):
                t = k / (n - 1)
                x = XL + 0.05 + t * (ALLEY_W - 0.1)
                zz = z + j * 0.12 - sag * 4 * t * (1 - t)
                sp.points[k].co = (x, y + j * 0.1, zz, 1.0)
            cu.materials.append(rubber)
            put(bpy.data.objects.new("Cable", cu))


def build_lights_and_signs():
    # --- Sodium wall lamp with volumetric cone (left wall, mid alley)
    lamp_y = 2.5
    steel = mat_plain("LampMetal", (0.02, 0.02, 0.022), 0.4, 0.8)
    box("LampArm", (0.5, 0.06, 0.06), (XL + 0.25, lamp_y, 5.35), steel, bevel=0)
    cylinder("LampShadeCone", 0.32, 0.2, (XL + 0.62, lamp_y, 5.2), steel, segs=24, radius2=0.08)
    sphere("LampBulb", (0.07, 0.07, 0.07), (XL + 0.62, lamp_y, 5.08), mat_emission("Bulb", (1.0, 0.65, 0.3), 40.0))
    lamp = add_light("SodiumLamp", "SPOT", (XL + 0.62, lamp_y, 5.1), (0, 0, 0), 1400, (1.0, 0.62, 0.28),
                     spot_size=math.radians(120), spot_blend=0.8, shadow_soft_size=0.08)
    flicker(lamp, 1400, 0.05)
    # Soft fill from the lamp so the walls pick up some warmth
    add_light("LampBounce", "POINT", (XL + 0.9, lamp_y, 4.2), (0, 0, 0), 35, (1.0, 0.6, 0.3), shadow_soft_size=0.6)

    # --- Red neon BAR on the right wall
    red = mat_emission("NeonRed", (1.0, 0.04, 0.06), 14.0)
    backing = mat_plain("SignBoard", (0.01, 0.01, 0.012), 0.5)
    box("BarBoard", (0.08, 2.1, 0.8), (XR - 0.04, -6.0, 3.6), backing, bevel=0.01)
    neon_text("BarSign", "BAR", 0.62, (XR - 0.1, -6.0, 3.6), FACE_MINUS_X, red)
    for dy in (-0.9, 0.9):
        box("SignBracket", (0.2, 0.03, 0.03), (XR - 0.1, -6.0 + dy, 4.05), backing, bevel=0)
    barl = add_light("BarLight", "AREA", (XR - 0.35, -6.0, 3.6), (0, R90, 0), 260, (1.0, 0.05, 0.08),
                     shape="RECTANGLE", size=1.8, size_y=0.6)
    flicker(barl, 260, 0.35)

    # --- Cyan OPEN sign on the left wall (further down)
    cyan = mat_emission("NeonCyan", (0.1, 0.9, 1.0), 12.0)
    box("OpenBoard", (0.08, 2.4, 0.75), (XL + 0.04, -14.0, 3.1), backing, bevel=0.01)
    neon_text("OpenSign", "OPEN", 0.5, (XL + 0.1, -14.0, 3.1), FACE_PLUS_X, cyan)
    add_light("OpenLight", "AREA", (XL + 0.35, -14.0, 3.1), (0, -R90, 0), 200, (0.1, 0.85, 1.0),
              shape="RECTANGLE", size=2.0, size_y=0.6)

    # --- Green EXIT over the door
    green = mat_emission("ExitGreen", (0.1, 1.0, 0.25), 8.0)
    box("ExitBoard", (0.08, 0.75, 0.3), (XL + 0.04, -10.5, 2.95), backing, bevel=0.01)
    neon_text("ExitSign", "EXIT", 0.19, (XL + 0.09, -10.5, 2.95), FACE_PLUS_X, green)
    add_light("ExitLight", "AREA", (XL + 0.3, -10.5, 2.8), (0, -R90, 0), 40, (0.15, 1.0, 0.3),
              shape="RECTANGLE", size=0.7, size_y=0.3)

    # --- Warm street glow at the alley end (bokeh through the rain)
    add_light("StreetLight", "AREA", (0, Y_FAR + 1.0, 2.2), (R90, 0, 0), 1800, (1.0, 0.55, 0.22),
              shape="RECTANGLE", size=ALLEY_W - 0.4, size_y=3.0)
    # --- Cold moonlight / city glow from above
    add_light("SkyFill", "AREA", (0, -1.0, WALL_H + 1.5), (0, 0, 0), 450, (0.35, 0.5, 0.95),
              shape="RECTANGLE", size=ALLEY_W, size_y=ALLEY_L)
    # --- Faint warm light behind the camera so the near ground is not black
    add_light("Kicker", "AREA", (0.0, Y_NEAR - 1.0, 4.0), (math.radians(-80), 0, 0),
              60, (0.45, 0.55, 0.9), shape="RECTANGLE", size=3.0, size_y=2.0)


def build_figure():
    cloth = mat_plain("Coat", (0.006, 0.006, 0.007), 0.6, 0.0, 50.0)
    x, y = 0.25, -8.5
    cylinder("Coat", 0.30, 1.25, (x, y, 0.95), cloth, segs=20, radius2=0.18)
    cylinder("Legs", 0.14, 0.4, (x, y, 0.2), cloth, segs=14)
    cylinder("Shoulders", 0.19, 0.28, (x, y, 1.62), cloth, segs=14, radius2=0.22)
    sphere("Head", (0.1, 0.11, 0.12), (x, y, 1.82), cloth)
    cylinder("UmbrellaPole", 0.012, 0.7, (x + 0.15, y, 2.0), cloth, segs=8)
    cylinder("Umbrella", 0.7, 0.22, (x + 0.15, y, 2.28), cloth, segs=32, radius2=0.03)
    # rim light from the street glow makes the silhouette read
    add_light("FigureRim", "SPOT", (x + 1.0, y - 3.0, 2.8), (math.radians(80), 0, math.radians(20)),
              200, (1.0, 0.7, 0.4), spot_size=math.radians(35), spot_blend=0.6, shadow_soft_size=0.3)


def build_fog():
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= ALLEY_W
        v.co.y *= ALLEY_L + 1.0
        v.co.z *= WALL_H
    me = bpy.data.meshes.new("FogBox")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat_fog())
    ob = put(bpy.data.objects.new("FogBox", me))
    ob.location = (0, (Y_NEAR + Y_FAR) / 2, WALL_H / 2)
    ob.display_type = "WIRE"
    ob.visible_shadow = False
    return ob


def build_rain(frames):
    fall_speed = 9.5
    emit_z = 16.0
    life = int(emit_z / fall_speed * FPS) + 6
    lean = math.atan2(RAIN_WIND, fall_speed)       # lean angle of every streak
    drift = RAIN_WIND * life / FPS                 # how far a drop travels sideways
    emit_w = ALLEY_W + abs(drift)                  # wider emitter so the alley stays full
    src_mesh = bmesh.new()
    # Pointed spindle (a stretched sphere): thin tips, widest in the middle, 0.4 m long
    bmesh.ops.create_uvsphere(src_mesh, u_segments=6, v_segments=6, radius=1.0)
    for v in src_mesh.verts:
        v.co.x *= 0.007
        v.co.y *= 0.007
        v.co.z *= 0.20
    # tilt the streak so it points along the wind-blown path of the drop
    bmesh.ops.rotate(src_mesh, cent=(0, 0, 0),
                     matrix=mathutils.Matrix.Rotation(-lean, 3, "Y"), verts=src_mesh.verts)
    me = bpy.data.meshes.new("RainDropMesh")
    src_mesh.to_mesh(me)
    src_mesh.free()
    me.materials.append(mat_rain())
    drop = bpy.data.objects.new("RainDrop", me)
    coll = bpy.data.collections.new("RainSource")
    scene.collection.children.link(coll)
    coll.objects.link(drop)
    # Keep the source object out of the render; particles still instance it
    for lc in bpy.context.view_layer.layer_collection.children:
        if lc.name == "RainSource":
            lc.exclude = True

    emitter = plane("RainEmitter", emit_w, ALLEY_L, (-drift / 2, (Y_NEAR + Y_FAR) / 2, emit_z), (0, 0, 0),
                    mat_plain("EmitterDummy", (0, 0, 0), 1.0))
    emitter.show_instancer_for_render = False
    emitter.show_instancer_for_viewport = False

    ps_mod = emitter.modifiers.new("Rain", "PARTICLE_SYSTEM")
    s = ps_mod.particle_system.settings
    start = -life
    span = frames - start
    s.count = int(RAIN_ALIVE * (emit_w / ALLEY_W) * span / life)
    s.frame_start = start
    s.frame_end = frames
    s.lifetime = life
    s.emit_from = "FACE"
    s.distribution = "RAND"
    s.normal_factor = -fall_speed
    s.factor_random = 0.8
    s.effector_weights.gravity = 0.0
    s.object_align_factor = (RAIN_WIND, 0.0, 0.0)   # sideways push along +x
    s.render_type = "OBJECT"
    s.instance_object = drop
    s.particle_size = 1.0
    s.size_random = 0.5
    s.use_rotations = False
    s.display_percentage = 15


def build_camera(frames):
    # Target the camera looks at (with a hint of handheld drift)
    target = bpy.data.objects.new("CamTarget", None)
    target.empty_display_type = "PLAIN_AXES"
    target.empty_display_size = 0.3
    put(target)
    target.location = (0.0, -6.0, 2.7)
    dx = target.driver_add("location", 0)
    dx.driver.type = "SCRIPTED"
    dx.driver.expression = "0.10*sin(frame*0.11)+0.05*sin(frame*0.29)"
    dz = target.driver_add("location", 2)
    dz.driver.type = "SCRIPTED"
    dz.driver.expression = "2.7+0.06*sin(frame*0.17)+0.03*sin(frame*0.43)"

    cd = bpy.data.cameras.new("Cam")
    cd.lens = 32
    cd.sensor_width = 36
    cd.clip_end = 200
    cd.dof.use_dof = LEVEL >= 8
    cd.dof.aperture_fstop = 1.8
    cam = put(bpy.data.objects.new("Cam", cd))
    cam.location = (0.55, Y_NEAR - 3.0, 1.55)
    c = cam.constraints.new("TRACK_TO")
    c.target = target
    c.track_axis = "TRACK_NEGATIVE_Z"
    c.up_axis = "UP_Y"

    # focus point always 9 m in front of the camera
    focus = bpy.data.objects.new("Focus", None)
    focus.empty_display_type = "SPHERE"
    focus.empty_display_size = 0.2
    put(focus)
    focus.parent = cam
    focus.location = (0, 0, -9.0)
    cd.dof.focus_object = focus

    # slow push-in
    try:
        bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
    except Exception:
        pass
    cam.location = (0.55, Y_NEAR - 3.0, 1.55)
    cam.keyframe_insert("location", frame=1)
    cam.location = (0.30, Y_NEAR - 8.5, 1.45)
    cam.keyframe_insert("location", frame=frames)
    scene.camera = cam
    return cam


# --------------------------------------------------------------------------
# Render / colour settings
# --------------------------------------------------------------------------
def setup_render(frames):
    r = scene.render
    r.engine = "CYCLES"
    r.fps = FPS
    r.resolution_x, r.resolution_y = (1080, 1920) if VERTICAL else (1920, 1080)
    r.resolution_percentage = 50 if DRAFT else 100
    scene.frame_start = 1
    scene.frame_end = frames
    r.use_motion_blur = LEVEL >= 8
    r.motion_blur_shutter = 0.5

    cy = scene.cycles
    cy.samples = 24 if DRAFT else 192
    cy.use_adaptive_sampling = True
    cy.adaptive_threshold = 0.03 if DRAFT else 0.015
    cy.use_denoising = True
    try:
        cy.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        pass
    cy.max_bounces = 6 if DRAFT else 8
    cy.diffuse_bounces = 2 if DRAFT else 3
    cy.glossy_bounces = 4 if DRAFT else 6
    cy.transmission_bounces = 2
    cy.volume_bounces = 1
    cy.transparent_max_bounces = 12
    cy.caustics_reflective = False
    cy.caustics_refractive = False
    cy.sample_clamp_indirect = 6.0
    cy.sample_clamp_direct = 0.0
    try:
        cy.volume_step_rate = 1.5 if DRAFT else 1.0
        cy.volume_max_steps = 256
    except Exception:
        pass

    # Use the GPU if Blender can find one, otherwise CPU
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
        for kind in ("OPTIX", "CUDA", "HIP", "ONEAPI", "METAL"):
            try:
                prefs.compute_device_type = kind
                prefs.get_devices()
            except Exception:
                continue
            gpus = [d for d in prefs.devices if d.type == kind]
            if gpus:
                for d in prefs.devices:
                    d.use = d.type == kind
                cy.device = "GPU"
                print("[alley] rendering on", kind)
                break
    except Exception as e:
        print("[alley] GPU setup skipped:", e)

    # Colour: filmic/AgX with a contrasty night look
    vs = scene.view_settings
    if LEVEL < 8:           # plain colour until the film step
        for name in ("Standard",):
            vs.view_transform = name
        try:
            vs.look = "None"
        except Exception:
            pass
        vs.exposure = 0.0
        try:
            scene.use_nodes = False
        except Exception:
            pass
        return
    for name in ("AgX", "Filmic"):
        try:
            vs.view_transform = name
            break
        except Exception:
            continue
    for look in ("Medium High Contrast", "AgX - Medium High Contrast",
                 "Filmic - Medium High Contrast", "High Contrast"):
        try:
            vs.look = look
            break
        except Exception:
            continue
    vs.exposure = 0.0

    # Compositor: soft bloom + a touch of lens dispersion
    try:
        scene.use_nodes = True
        nt = scene.node_tree
        nt.nodes.clear()
        rl = nt.nodes.new("CompositorNodeRLayers")
        glare = nt.nodes.new("CompositorNodeGlare")
        glare.glare_type = "FOG_GLOW"
        glare.quality = "MEDIUM"
        glare.threshold = 0.9
        glare.size = 7
        glare.mix = -0.3
        lens = nt.nodes.new("CompositorNodeLensdist")
        lens.inputs["Dispersion"].default_value = 0.012
        comp = nt.nodes.new("CompositorNodeComposite")
        nt.links.new(rl.outputs["Image"], glare.inputs["Image"])
        nt.links.new(glare.outputs["Image"], lens.inputs["Image"])
        nt.links.new(lens.outputs["Image"], comp.inputs["Image"])
    except Exception as e:
        print("[alley] compositor effects skipped:", e)


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------
def build_scene():
    """Build the alley up to step LEVEL."""
    global scene
    clear_scene()
    scene = bpy.context.scene
    frames = max(1, int(SECONDS * FPS))
    build_world()                                   # 1 shapes
    if LEVEL < 5:
        build_work_light()
    build_shell()
    build_windows()
    build_fire_escape()
    build_props()
    build_cables()
    build_lights_and_signs()                        # signs always, lights from step 5
    if ADD_FIGURE:
        build_figure()
    if LEVEL <= 2:
        simplify_materials()                        # 1 clay, 2 flat colours
    if LEVEL >= 6:
        build_fog()
    if LEVEL >= 7:
        build_rain(frames)
    build_camera(frames)
    setup_render(frames)
    print("[alley] step %d (%s) built: %d frames @ %d fps" % (LEVEL, STAGES[LEVEL - 1], frames, FPS))
    return frames


def render_still(path, frame=60):
    scene.frame_set(frame)
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)


def main():
    global LEVEL, DRAFT
    if "--all-stages" in ARGS:
        os.makedirs(OUT_DIR, exist_ok=True)
        DRAFT = True
        for lv in range(1, len(STAGES) + 1):
            LEVEL = lv
            frames = build_scene()
            render_still(os.path.join(OUT_DIR, "step_%d_%s.png" % (lv, STAGES[lv - 1])), min(60, frames))
        return

    frames = build_scene()
    do_still = "--still" in ARGS
    do_anim = "--anim" in ARGS
    if do_still or do_anim or "--save" in ARGS:
        os.makedirs(OUT_DIR, exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT_DIR, "rainy_alley.blend"))
    if do_still:
        render_still(os.path.join(OUT_DIR, "rainy_alley.png"), min(60, frames))
    elif do_anim:
        scene.render.image_settings.file_format = "FFMPEG"
        scene.render.ffmpeg.format = "MPEG4"
        scene.render.ffmpeg.codec = "H264"
        scene.render.ffmpeg.constant_rate_factor = "MEDIUM"
        scene.render.ffmpeg.audio_codec = "NONE"
        scene.render.filepath = os.path.join(OUT_DIR, "rainy_alley.mp4")
        bpy.ops.render.render(animation=True)


main()
