# Orbit (fictional product): the brand object, a lacquered planet with rings.  blender -b -P render.py -- <test|all> <outdir>
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio import *
MODE, OUT = args()[:2]

def gloss(name, color, metal=0.0, rough=.16, coat=1.0):
    m = mat(name, color, metal, rough); I = m.node_tree.nodes['Principled BSDF'].inputs
    I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .05
    return m

violet = gloss('violet', '#8a5cff', 0, .34, .7)
I = violet.node_tree.nodes['Principled BSDF'].inputs; I['Emission Color'].default_value = srgb('#6b3df0'); I['Emission Strength'].default_value = .22; coral = gloss('coral', '#ff7a59'); mint = gloss('mint', '#4fe0b0'); chrome = gloss('chrome', '#d9dcf5', 1, .12, .3)
g = empty('orbit')

def ball(name, r, loc, material):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=6, radius=r)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(material)
    for p in me.polygons: p.use_smooth = True
    o = link(bpy.data.objects.new(name, me), g); o.location = loc
    return o

ball('planet', 1.5, (0, 0, 0), violet)

def ring(radius, tilt, spin, thick, moon, moon_r, angle):
    R = Matrix.Rotation(math.radians(spin), 3, 'Z') @ Matrix.Rotation(math.radians(tilt), 3, 'X')
    path = [R @ Vector((radius * math.cos(a), radius * math.sin(a), 0)) for a in (2 * math.pi * i / 180 for i in range(182))]
    sweep('ring', path, lambda t: (thick, thick, 2), chrome, g, csec=16, up=tuple(R @ Vector((0, 0, 1))))
    a = math.radians(angle)
    ball('moon', moon_r, R @ Vector((radius * math.cos(a), radius * math.sin(a), 0)), moon)

from mathutils import Vector, Matrix
ring(2.3, 68, 24, .045, coral, .34, 250)
ring(2.95, 76, -30, .03, mint, .22, 325)
ring(3.55, 58, 62, .022, chrome, .16, 110)

world(.9, color='#8d86d8')
area((-7, -3, 7), 1700, 4, color=(1, .95, 1)); area((8, -1, 1), 2200, 4, color=(1, .5, .35)); area((-2, 8, -2), 500, 5, color=(.45, .55, 1))
setup(look_name='AgX - Medium High Contrast')
view(0, 8, 30, (0, 0, 0), 110, ortho=7.6)
render(OUT, 'orbit', *((600, 520) if MODE == 'test' else (1500, 1300)), 24 if MODE == 'test' else 128)
