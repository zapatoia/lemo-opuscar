"""«Latido»: el interior de un reloj mecánico, modelado y animado por código (Blender/Cycles).
Uso: python escena.py --shot A|B|C --frames 1-96 --out DIR [--res 1920x1080] [--spp 64]
Unidad = 1 mm. El reloj está visto por el lado del movimiento (eje Z hacia arriba)."""
import bpy, math, sys, os, argparse, random, time
from math import sin, cos, pi, radians as rad
from mathutils import Vector
from shapely.geometry import Point, Polygon, LineString, box
from shapely.ops import unary_union
from shapely import affinity

ap = argparse.ArgumentParser()
ap.add_argument("--shot", default="C"); ap.add_argument("--frames", default="1-1")
ap.add_argument("--out", default="/tmp/rel"); ap.add_argument("--res", default="960x540")
ap.add_argument("--spp", type=int, default=48); ap.add_argument("--save", default="")
A = ap.parse_args()
FPS = 24
SHOTS = {"A": (0.0, 72), "B": (3.0, 72), "C": (6.0, 120)}   # inicio (s), fotogramas
random.seed(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
COL = S.collection

# ------------------------------------------------------------------ materiales
def mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    return m, m.node_tree, m.node_tree.nodes["Principled BSDF"]

class N:
    """Atajo para encadenar nodos."""
    def __init__(s, nt): s.nt = nt
    def new(s, t, **kw):
        n = s.nt.nodes.new(t)
        for k, v in kw.items(): setattr(n, k, v)
        return n
    def link(s, a, b): s.nt.links.new(a, b)
    def put(s, sock, v):
        if hasattr(v, "is_output"): s.link(v, sock)
        else: sock.default_value = v
    def math(s, op, a, b=0.0, c=0.0):
        n = s.new("ShaderNodeMath", operation=op)
        for i, v in enumerate((a, b, c)): s.put(n.inputs[i], v)
        return n.outputs[0]
    def xyz(s, v):
        n = s.new("ShaderNodeSeparateXYZ"); s.link(v, n.inputs[0]); return n.outputs
    def comb(s, x, y, z):
        n = s.new("ShaderNodeCombineXYZ")
        for i, v in enumerate((x, y, z)): s.put(n.inputs[i], v)
        return n.outputs[0]
    def obj(s): return s.new("ShaderNodeTexCoord").outputs["Object"]
    def noise(s, v, scale, detail=3.0):
        n = s.new("ShaderNodeTexNoise"); s.link(v, n.inputs["Vector"])
        n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = detail
        return n.outputs[0]
    def mapr(s, v, a, b, c, d):
        n = s.new("ShaderNodeMapRange"); s.link(v, n.inputs[0])
        for i, x in enumerate((a, b, c, d)): n.inputs[i + 1].default_value = x
        return n.outputs[0]
    def mix(s, f, a, b):
        n = s.new("ShaderNodeMix", data_type="FLOAT"); s.put(n.inputs[0], f); s.put(n.inputs[2], a); s.put(n.inputs[3], b)
        return n.outputs[0]
    def bump(s, h, strength, dist):
        n = s.new("ShaderNodeBump"); s.put(n.inputs["Height"], h)
        n.inputs["Strength"].default_value = strength; n.inputs["Distance"].default_value = dist
        return n.outputs[0]

def metal(name, color, rough, finish=None, aniso=0.75, top_rough=None, stripe_w=1.9, stripe_ang=0.0):
    """finish: None pulido · 'sun' caracol/circular · 'geneva' côtes de Genève · 'perlage' · 'brush' lineal
    El acabado solo va en las caras horizontales; biseles y cantos quedan pulidos."""
    m, nt, b = mat(name); g = N(nt)
    b.inputs["Base Color"].default_value = (*color, 1); b.inputs["Metallic"].default_value = 1
    P = g.obj(); x, y, z = g.xyz(P)
    smudge = g.noise(P, 0.55, 4)
    r_pol = g.mapr(smudge, 0.35, 0.7, rough * 0.8, rough * 1.35)
    if not finish:
        g.link(r_pol, b.inputs["Roughness"])
        g.link(g.bump(g.noise(P, 3, 2), 0.015, 0.02), b.inputs["Normal"])
        return m
    nz = g.xyz(g.new("ShaderNodeNewGeometry").outputs["Normal"])[2]
    top = g.math("GREATER_THAN", g.math("ABSOLUTE", nz), 0.98)
    tr = top_rough or 0.27
    if finish == "sun":
        r = g.math("SQRT", g.math("ADD", g.math("MULTIPLY", x, x), g.math("MULTIPLY", y, y)))
        tan = g.comb(g.math("MULTIPLY", y, -1), x, 0.0)
        grain = g.noise(g.comb(g.math("MULTIPLY", r, 22), 0.0, 0.0), 1.0, 4)
    elif finish == "brush":
        tan = g.comb(1.0, 0.0, 0.0)
        grain = g.noise(g.comb(g.math("MULTIPLY", x, 0.4), g.math("MULTIPLY", y, 25), z), 1.0, 3)
    elif finish == "geneva":
        ca, sa = cos(stripe_ang), sin(stripe_ang)
        u = g.math("ADD", g.math("MULTIPLY", x, ca), g.math("MULTIPLY", y, sa))
        v = g.math("ADD", g.math("MULTIPLY", x, -sa), g.math("MULTIPLY", y, ca))
        f = g.math("FRACT", g.math("DIVIDE", u, stripe_w))
        ang = g.math("MULTIPLY", g.math("SUBTRACT", f, 0.5), rad(125))
        ang = g.math("ADD", ang, stripe_ang + pi / 2)
        tan = g.comb(g.math("COSINE", ang), g.math("SINE", ang), 0.0)
        # arcos finos de la muela dentro de cada franja
        fc = g.math("SUBTRACT", f, 0.5)
        arc = g.math("ADD", g.math("MULTIPLY", v, 1.0), g.math("MULTIPLY", g.math("MULTIPLY", fc, fc), stripe_w * 1.3))
        grain = g.noise(g.comb(g.math("MULTIPLY", arc, 16), g.math("FLOOR", g.math("DIVIDE", u, stripe_w)), 0.0), 1.0, 3)
    elif finish == "perlage":
        vo = g.new("ShaderNodeTexVoronoi", voronoi_dimensions="2D"); g.link(P, vo.inputs["Vector"])
        vo.inputs["Scale"].default_value = 0.95; vo.inputs["Randomness"].default_value = 0.0
        d = g.new("ShaderNodeVectorMath", operation="SUBTRACT"); g.link(P, d.inputs[0]); g.link(vo.outputs["Position"], d.inputs[1])
        sc = g.new("ShaderNodeVectorMath", operation="SCALE"); g.link(P, sc.inputs[0]); sc.inputs[3].default_value = 1.0
        dx, dy, _ = g.xyz(d.outputs[0])
        tan = g.comb(g.math("MULTIPLY", dy, -1), dx, 0.0)
        grain = g.noise(g.comb(g.math("MULTIPLY", vo.outputs["Distance"], 34), 0.0, 0.0), 1.0, 3)
    g.link(tan, b.inputs["Tangent"])
    g.link(g.math("MULTIPLY", top, aniso), b.inputs["Anisotropic"])
    rt = g.math("ADD", g.mapr(grain, 0.3, 0.7, tr * 0.75, tr * 1.25), g.mapr(smudge, 0.4, 0.7, 0.0, 0.05))
    g.link(g.mix(top, r_pol, rt), b.inputs["Roughness"])
    g.link(g.bump(g.math("MULTIPLY", grain, top), 0.10, 0.02), b.inputs["Normal"])
    return m

RHO = (0.78, 0.77, 0.75); STEEL = (0.62, 0.62, 0.63); GOLD = (0.93, 0.64, 0.32); BRASS = (0.88, 0.62, 0.30)
M = {}
M["plate"] = metal("Platina", (0.72, 0.70, 0.67), 0.16, "perlage", 0.85, 0.24)
M["bridge"] = metal("Puente", RHO, 0.07, "geneva", 0.85, 0.24, 2.1, rad(28))
M["cock"] = metal("PuenteVolante", RHO, 0.07, "geneva", 0.85, 0.24, 2.1, rad(28))
M["wheel"] = metal("RuedaOro", GOLD, 0.10, "sun", 0.8, 0.22)
M["ratchet"] = metal("Rochete", STEEL, 0.08, "sun", 0.88, 0.24)
M["steel"] = metal("Acero", STEEL, 0.09)
M["black"] = metal("AceroNegro", (0.42, 0.42, 0.44), 0.05)
M["balance"] = metal("Volante", GOLD, 0.09, "sun", 0.6, 0.16)
M["gold"] = metal("OroPulido", GOLD, 0.10)
M["blue"] = metal("Azulado", (0.018, 0.055, 0.36), 0.12, "sun", 0.5, 0.16)
M["case"] = metal("Caja", (0.66, 0.655, 0.65), 0.06)
M["caseb"] = metal("CajaSatinada", (0.6, 0.6, 0.6), 0.2, "sun", 0.8, 0.3)
M["engrave"] = metal("Grabado", (0.10, 0.055, 0.02), 0.4)
M["dark"] = metal("Pivote", (0.35, 0.35, 0.36), 0.12)

def ruby():
    m, nt, b = mat("Rubi")
    b.inputs["Base Color"].default_value = (0.86, 0.025, 0.13, 1); b.inputs["Roughness"].default_value = 0.03
    b.inputs["IOR"].default_value = 1.77; b.inputs["Transmission Weight"].default_value = 0.82
    b.inputs["Coat Weight"].default_value = 0.6; b.inputs["Coat Roughness"].default_value = 0.02
    b.inputs["Emission Color"].default_value = (0.8, 0.0, 0.05, 1); b.inputs["Emission Strength"].default_value = 0.05
    return m
M["ruby"] = ruby()

def slate():
    m, nt, b = mat("Pizarra"); g = N(nt); P = g.obj()
    n1 = g.noise(P, 0.05, 8); n2 = g.noise(P, 0.9, 6)
    cr = g.new("ShaderNodeValToRGB"); g.link(n1, cr.inputs[0])
    cr.color_ramp.elements[0].position = .35; cr.color_ramp.elements[0].color = (0.010, 0.011, 0.013, 1)
    cr.color_ramp.elements[1].position = .7; cr.color_ramp.elements[1].color = (0.034, 0.035, 0.038, 1)
    g.link(cr.outputs[0], b.inputs["Base Color"])
    g.link(g.mapr(n2, 0.3, 0.7, 0.28, 0.55), b.inputs["Roughness"])
    h = g.math("ADD", g.math("MULTIPLY", n1, 3.0), g.math("MULTIPLY", n2, 0.45))
    g.link(g.bump(h, 0.55, 0.9), b.inputs["Normal"])
    return m
M["slate"] = slate()

# ------------------------------------------------------------------ geometría
def extrude(poly, z0, z1, m, name="p", bevel=0.06, loc=(0, 0), res=0, parent=None, smooth=32):
    """Polígono shapely → sólido con bisel, usando curvas 2D de Blender (admite agujeros)."""
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "2D"; cu.fill_mode = "BOTH"
    h = (z1 - z0) / 2
    bevel = min(bevel, h * 0.9)
    cu.extrude = h - bevel; cu.bevel_depth = bevel; cu.bevel_resolution = res; cu.offset = -bevel
    for pg in (poly.geoms if hasattr(poly, "geoms") else [poly]):
        for ring in [pg.exterior, *pg.interiors]:
            pts = list(ring.coords)[:-1]
            sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1); sp.use_cyclic_u = True
            sp.points.foreach_set("co", [c for p in pts for c in (p[0], p[1], 0, 1)])
    tmp = bpy.data.objects.new(name, cu); COL.objects.link(tmp)
    me = bpy.data.meshes.new_from_object(tmp.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(tmp); bpy.data.curves.remove(cu)
    # suelda costuras entre tapas y cantos
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.set_sharp_from_angle(angle=rad(smooth))
    me.materials.clear(); me.materials.append(m)
    ob = bpy.data.objects.new(name, me); COL.objects.link(ob)
    ob.location = (loc[0], loc[1], (z0 + z1) / 2)
    if parent: ob.parent = parent
    return ob

def lathe(profile, m, name="l", loc=(0, 0, 0), seg=128, smooth=30, closed=False):
    v, f = [], []; k = len(profile)
    for i in range(seg):
        a = 2 * pi * i / seg
        v += [(r * cos(a), r * sin(a), z) for r, z in profile]
    for i in range(seg):
        j = (i + 1) % seg
        for q in range(k if closed else k - 1):
            w = (q + 1) % k
            f.append((i * k + q, j * k + q, j * k + w, i * k + w))
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f)
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.set_sharp_from_angle(angle=rad(smooth)); me.materials.append(m)
    ob = bpy.data.objects.new(name, me); COL.objects.link(ob); ob.location = loc
    return ob

def circ(x, y, r, n=32): return Point(x, y).buffer(r, quad_segs=n)
def rnd(p, r): return p.buffer(r).buffer(-2 * r).buffer(r)      # redondea esquinas
def empty(loc, name):
    e = bpy.data.objects.new(name, None); COL.objects.link(e); e.location = (*loc, 0); return e

def gear_poly(n, r, depth, duty=0.46, saw=0.0):
    """Rueda dentada de perfil redondeado. r = radio primitivo."""
    pts = []; ra, rf = r + depth * 0.46, r - depth * 0.54; p = 2 * pi / n
    prof = [(-.5, rf), (-duty * .56, rf + depth * .08), (-duty * .5, r - depth * .08), (-duty * .40, r + depth * .2),
            (-duty * .2, ra - depth * .05), (0, ra), (duty * .2, ra - depth * .05), (duty * .40, r + depth * .2),
            (duty * .5, r - depth * .08), (duty * .56, rf + depth * .08)]
    for i in range(n):
        for a, q in prof:
            sh = saw * (q - rf) / depth
            pts.append((q * cos((i + a + sh) * p), q * sin((i + a + sh) * p)))
    return Polygon(pts)

def spokes(poly, r_in, r_hub, n, w, taper=0.0):
    """Vacía los brazos de una rueda."""
    ring = circ(0, 0, r_in, 48).difference(circ(0, 0, r_hub))
    arms = [affinity.rotate(Polygon([(0, -w * .5 * (1 + taper)), (r_in * 1.1, -w * .5), (r_in * 1.1, w * .5), (0, w * .5 * (1 + taper))]), 360 * i / n, origin=(0, 0)) for i in range(n)]
    holes = ring.difference(unary_union(arms))
    return poly.difference(holes.buffer(-0.14).buffer(0.14))

def jewel(x, y, z, r=0.62, chaton=True, pivot=True):
    if chaton: lathe([(r * 1.02, z - .3), (r * 1.02, z + .02), (r * 1.10, z + .07), (r * 1.42, z + .07), (r * 1.50, z + .0), (r * 1.5, z - .3)], M["gold"], "Chaton", (x, y, 0), 64)
    rh = r * .2
    prof = [(rh, z - .3), (rh, z - .06), (r * .55, z + .02), (r * .62, z + .035), (r * .93, z + .035), (r, z - .02), (r, z - .3)]
    lathe(prof, M["ruby"], "Rubi", (x, y, 0), 64, closed=True)
    if pivot: lathe([(0, z + .03), (rh * .55, z + .025), (rh * .85, z - .02), (rh * .85, z - .5), (0, z - .5)], M["steel"], "Pivote", (x, y, 0), 32)

def screw(x, y, z, r=0.75, m="blue", ang=None, h=0.42, parent=None):
    a = random.uniform(0, 180) if ang is None else ang
    slot = affinity.rotate(box(-2 * r, -r * .13, 2 * r, r * .13), a, origin=(0, 0))
    c = circ(0, 0, r, 24)
    extrude(c, z - .1, z + h * .52, M[m], "TornilloBase", .02, (x, y))
    extrude(c.difference(slot), z + h * .4, z + h, M[m], "Tornillo", .07, (x, y), res=2)
    lathe([(r * 1.04, z + .004), (r * 1.22, z + .004)], M["dark"], "Avellanado", (x, y, 0), 48)

# posiciones de los ejes
B = Vector((-6.2, -6.6)); dirE = rad(20)
E = B + 6.6 * Vector((cos(dirE), sin(dirE))); PF = B + 3.75 * Vector((cos(dirE), sin(dirE)))
F = E + 4.15 * Vector((cos(rad(40)), sin(rad(40))))
T = F + 4.5 * Vector((cos(rad(95)), sin(rad(95))))
C = T + 5.45 * Vector((cos(rad(190)), sin(rad(190))))
R = C + 5.9 * Vector((cos(rad(110)), sin(rad(110))))
K = R + 6.45 * Vector((cos(rad(8)), sin(rad(8))))

# platina y aro
plate = circ(0, 0, 14.7, 90).difference(unary_union([circ(*B, 5.0, 48)]))
extrude(plate, 0, 1.0, M["plate"], "Platina", .12)
extrude(circ(0, 0, 14.7, 90), -.8, 0.05, M["plate"], "PlatinaFondo", .1)

# ruedas del tren (con eje, piñón y cubo)
def wheel(name, pos, n, r, z, th, depth, arms, pin_n, pin_r, pz0, pz1, m="wheel", w=.5):
    e = empty(pos, name)
    g = spokes(gear_poly(n, r, depth), r - depth - .5, .95, arms, w, .5)
    extrude(g, z, z + th, M[m], name + "R", .035, parent=e)
    extrude(circ(0, 0, .72, 24), z - .12, z + th + .16, M["steel"], name + "Cubo", .06, parent=e, res=1)
    extrude(gear_poly(pin_n, pin_r, .32, .5), pz0, pz1, M["black"], name + "Pinon", .03, parent=e)
    extrude(circ(0, 0, .2, 12), .6, 3.6, M["steel"], name + "Eje", .02, parent=e)
    return e
wC = wheel("Centro", C, 80, 4.8, 1.25, .28, .34, 5, 10, .9, 1.0, 2.6, w=.62)
wT = wheel("Tercera", T, 66, 3.9, 2.10, .26, .33, 5, 9, .65, 1.05, 1.95, w=.55)
wF = wheel("Cuarta", F, 60, 3.6, 1.62, .24, .33, 4, 9, .6, 1.95, 2.55, w=.5)
bar = empty(R, "Barrilete")
extrude(gear_poly(92, 5.0, .34), 1.15, 1.55, M["wheel"], "BarrR", .04, parent=bar)
extrude(circ(0, 0, 4.4, 64), 1.5, 2.7, M["wheel"], "BarrT", .15, parent=bar)

# escape: rueda de 15 dientes y áncora con paletas de rubí
def escape_poly(n=15, r=2.3):
    pts = []; p = 2 * pi / n
    for i in range(n):
        for a, q in [(0, 1.72), (.34, 1.76), (.50, 1.95), (.60, r - .10), (.62, r), (.80, r + .03), (.84, r - .07), (.80, 1.98), (.86, 1.80)]:
            pts.append((q * cos((i + a) * p), q * sin((i + a) * p)))
    return Polygon(pts)
wE = empty(E, "Escape")
extrude(spokes(escape_poly(), 1.42, .55, 4, .30, .4), 1.72, 1.98, M["steel"], "EscR", .03, parent=wE)
extrude(gear_poly(8, .55, .3, .5), 1.0, 1.7, M["black"], "EscP", .02, parent=wE)
extrude(circ(0, 0, .16, 12), .6, 3.6, M["steel"], "EscE", .02, parent=wE)
extrude(circ(0, 0, .4, 24), 1.98, 2.1, M["gold"], "EscC", .03, parent=wE)
anc = empty(PF, "Ancora"); anc.rotation_euler.z = dirE     # +X local mira a la rueda de escape
body = unary_union([LineString([(.25, 1.55), (.0, .8), (0, 0), (.0, -.8), (.25, -1.55)]).buffer(.24), circ(0, 0, .5),
                    LineString([(0, 0), (-2.2, 0)]).buffer(.17), LineString([(-2.1, 0), (-2.5, .3)]).buffer(.13), LineString([(-2.1, 0), (-2.5, -.3)]).buffer(.13)])
extrude(rnd(body, .1), 1.70, 2.0, M["steel"], "AncC", .05, parent=anc)
for s in (1, -1):
    pal = affinity.translate(affinity.rotate(box(-.2, -.13, .82, .13), -s * 22, origin=(0, 0)), .22, s * 1.5)
    extrude(pal, 1.66, 2.04, M["ruby"], "Paleta", .025, parent=anc)
extrude(circ(0, 0, .15, 12), .8, 3.0, M["steel"], "AncE", .02, parent=anc)

# volante, espiral y rodillo
bal = empty(B, "Volante"); ZB = 3.0
rim = circ(0, 0, 4.25, 90).difference(circ(0, 0, 3.72, 90))
arms = unary_union([affinity.rotate(Polygon([(0, -.34), (3.9, -.2), (3.9, .2), (0, .34)]), a, origin=(0, 0)) for a in (0, 120, 240)] + [circ(0, 0, .8)])
extrude(rnd(unary_union([rim, arms]), .12).intersection(circ(0, 0, 4.25, 90)), ZB, ZB + .62, M["balance"], "VolA", .09, parent=bal, res=1)
for i in range(18):
    a = 2 * pi * (i + .5) / 18
    s = lathe([(0, .52), (.17, .52), (.21, .47), (.21, .06), (.11, .03), (.11, -.3)], M["gold"] if i % 3 else M["blue"], "Masa", (4.25 * cos(a), 4.25 * sin(a), ZB + .31), 24)
    s.rotation_euler = (0, pi / 2, a); s.parent = bal
extrude(circ(0, 0, .16, 12), 1.0, 5.2, M["steel"], "VolE", .02, parent=bal)
extrude(circ(0, 0, .62, 24), 2.2, 2.4, M["steel"], "Platillo", .04, parent=bal)
extrude(circ(-.0, .0, .12).union(circ(.42, 0, .11)), 1.75, 2.25, M["ruby"], "Elipse", .02, parent=bal)
extrude(circ(0, 0, .5, 24), ZB + .62, ZB + 1.1, M["gold"], "Virola", .05, parent=bal)
# espiral: cinta azulada recalculada en cada fotograma
hs = bpy.data.curves.new("Espiral", "CURVE"); hs.dimensions = "3D"
prof = bpy.data.curves.new("EspPerfil", "CURVE"); prof.dimensions = "2D"
q = prof.splines.new("POLY"); q.points.add(3); q.use_cyclic_u = True
for i, c in enumerate([(-.024, -.13), (.024, -.13), (.024, .13), (-.024, .13)]): q.points[i].co = (*c, 0, 1)
po = bpy.data.objects.new("EspPerfil", prof); COL.objects.link(po); po.hide_render = True
hs.bevel_mode = "OBJECT"; hs.bevel_object = po; hs.twist_mode = "Z_UP"
NS, TURNS = 900, 11.5
sp = hs.splines.new("POLY"); sp.points.add(NS); hs.materials.append(M["blue"])
hso = bpy.data.objects.new("Espiral", hs); COL.objects.link(hso); hso.location = (*B, ZB + .88)
def set_spring(theta):
    co = []; a_out = rad(150)
    for i in range(NS + 1):
        s = i / NS                                    # 0 = virola, 1 = pitón
        r = .5 + (2.75 - .5) * s + .10 * (-theta / 3) * sin(pi * s)
        a = a_out - (1 - s) * TURNS * 2 * pi + theta * (1 - s)
        co += [r * cos(a), r * sin(a), 0, 1]
    sp.points.foreach_set("co", co); hs.update_tag()

# ------------------------------------------------------------------ puentes
Z0, Z1 = 2.95, 4.05
disc = circ(0, 0, 14.25, 90)
keep = unary_union([circ(*B, 5.15, 48)])
edge = Polygon([(-16, 3.4), (-9.5, 2.6), (-5.2, 0.6), (C.x - 1.4, C.y - 1.55), (C.x + 1.3, C.y - 1.5), (C.x + 2.0, 4.1), (3.2, 6.2), (8.2, 6.0), (16, 8.0), (16, 16), (-16, 16)])
barrel_bridge = rnd(edge.intersection(disc), .55).difference(keep)
arc = Polygon([(13.9 * cos(rad(a)), 13.9 * sin(rad(a))) for a in range(-66, 24, 2)] + [(10.6 * cos(rad(a)), 10.6 * sin(rad(a))) for a in range(22, -68, -2)])
hub = lambda p, r=1.35: circ(*p, r)
fingers = [LineString([(11.5, 1.2), (7.4, 3.3), tuple(T)]).buffer(.95), hub(T), LineString([(11.5, -3.4), (7.2, -2.9), tuple(F)]).buffer(.9), hub(F),
           LineString([(6.2, -10.4), (2.6, -7.6), tuple(E)]).buffer(.85), hub(E, 1.15)]
train_bridge = unary_union([arc.buffer(.1)] + fingers)
train_bridge = train_bridge.buffer(.7).buffer(-1.4).buffer(.7).intersection(disc).difference(keep)
if hasattr(train_bridge, "geoms"): train_bridge = max(train_bridge.geoms, key=lambda g: g.area)
def drill(p, pts, r): return p.difference(unary_union([circ(x, y, r) for x, y in pts]))
bridge_j = [tuple(T), tuple(F), tuple(E)]
extrude(drill(train_bridge, bridge_j, .9), Z0, Z1, M["bridge"], "PuenteTren", .2)
extrude(drill(barrel_bridge, [tuple(C)], .98), Z0, Z1, M["bridge"], "PuenteBarrilete", .2)
for p, r in ((T, .62), (F, .62), (E, .58), (C, .66)): jewel(*p, Z1 - .02, r)
# puente del volante, en voladizo
anchor = Vector((-12.0, -1.7))
cock = unary_union([circ(*anchor, 1.9), LineString([tuple(anchor), (-9.6, -3.2), tuple(B)]).buffer(1.05), circ(*B, 1.7)])
cock = cock.buffer(.8).buffer(-1.6).buffer(.8).intersection(circ(0, 0, 14.25, 90))
ZC0, ZC1 = 4.75, 5.85
extrude(drill(cock, [tuple(B)], 1.02), ZC0, ZC1, M["cock"], "PuenteVol", .2)
extrude(circ(*anchor, 1.75).intersection(circ(0, 0, 14.2, 90)), 1.0, ZC0 + .02, M["steel"], "PieVol", .05)
jewel(*B, ZC1 - .02, .7)
# raqueta de regulación
arr = LineString([(0, 0), (0, 2.9)]).buffer(.13).union(circ(0, 2.9, .22)).union(circ(0, 0, 1.75).difference(circ(0, 0, 1.32)))
rq = extrude(arr.difference(circ(0, 0, 1.32)), ZC1 + .02, ZC1 + .2, M["black"], "Raqueta", .04, tuple(B)); rq.rotation_euler.z = rad(-64)
pit = B + 2.75 * Vector((cos(rad(150)), sin(rad(150))))
extrude(circ(*pit, .28, 16), ZB + .6, ZC0 + .1, M["steel"], "Piton", .04)

# tornillos
for x, y in ((12.3, .8), (12.2, -4.6), (7.2, -10.2)): screw(x, y, Z1, .85)
for x, y in ((-12.2, 4.6), (7.4, 10.6), (11.3, 7.6)): screw(x, y, Z1, .85)
screw(*anchor, ZC1, .95)
screw(3.4, -12.6, 1.0, .7); screw(-1.6, -13.2, 1.0, .6)
for x, y in ((-10.4, -9.9),): pass
# rochete y rueda de corona sobre el puente
rat = extrude(gear_poly(54, 3.9, .42, .5), Z1 + .04, Z1 + .52, M["ratchet"], "Rochete", .07, tuple(R))
screw(*R, Z1 + .5, 1.15, h=.45)
cro = extrude(gear_poly(35, 2.53, .42, .5), Z1 + .04, Z1 + .48, M["ratchet"], "Corona", .07, tuple(K)); cro.rotation_euler.z = rad(3.2)
extrude(circ(0, 0, 1.25, 32), Z1 + .46, Z1 + .62, M["steel"], "CoronaT", .05, tuple(K))
for s in (-1, 1): screw(K.x + s * .55, K.y, Z1 + .6, .36, h=.2)
clk = rnd(LineString([(0, 0), (1.5, .5), (2.1, 1.3)]).buffer(.32).union(circ(0, 0, .62)), .1)
extrude(clk, Z1 + .05, Z1 + .4, M["black"], "Trinquete", .06, (R.x - 4.6, R.y - 3.6)); screw(R.x - 4.6, R.y - 3.6, Z1 + .38, .42, h=.2)

# grabados
import glob
FONT = next((f for p in ("*Serif*Regular*", "*Serif.ttf", "*Tinos*", "*.ttf") for f in sorted(glob.glob("/usr/share/fonts/**/" + p, recursive=True))), None)
def text(s, x, y, size, rot=0, z=Z1, sp=1.25):
    c = bpy.data.curves.new("Txt", "FONT"); c.body = s; c.size = size; c.extrude = .004; c.space_character = sp
    if FONT: c.font = bpy.data.fonts.load(FONT, check_existing=True)
    c.align_x = "CENTER"; c.align_y = "CENTER"; c.materials.append(M["engrave"])
    o = bpy.data.objects.new("Txt", c); COL.objects.link(o); o.location = (x, y, z + .004); o.rotation_euler.z = rot
def arc_text(s, r, a0, step, size, z=Z1):
    for i, ch in enumerate(s):
        a = a0 + i * step
        if ch != " ": text(ch, r * cos(a), r * sin(a), size, a + pi / 2, z)
arc_text("21 RUBÍES", 12.35, rad(-48), rad(2.65), .92)

# ------------------------------------------------------------------ caja
ri = 14.85
lathe([(ri, -1.2), (ri, 3.6), (ri + .5, 4.5), (ri + .9, 4.7)], M["caseb"], "AroInt", seg=256)
lathe([(ri + .9, 4.7), (ri + 1.1, 5.5), (ri + 1.35, 5.75), (ri + 1.8, 5.85), (ri + 2.5, 5.7), (ri + 3.1, 5.15), (ri + 3.45, 4.3), (ri + 3.5, 3.7)], M["case"], "Bisel", seg=256, smooth=50)
lathe([(ri + 3.5, 3.7), (ri + 3.3, 3.45), (ri + 3.3, 3.3), (ri + 4.0, 3.0), (ri + 4.35, 2.2), (ri + 4.4, .5), (ri + 4.4, -2.4), (ri + 4.0, -3.4), (ri + 2.6, -4.4), (0, -4.6)], M["case"], "Carrura", seg=256, smooth=38)
# asas
prof_l = Polygon([(-3, 2.4), (4, 2.9), (8.2, 2.0), (11.2, -1.0), (12.0, -4.2), (10.6, -4.3), (8.0, -2.6), (3, -2.8), (-3, -2.6)])
prof_l = prof_l.buffer(.8).buffer(-1.6).buffer(.8)
for sy in (1, -1):
    for sx in (1, -1):
        o = extrude(prof_l, -1.35, 1.35, M["case"], "Asa", .28, res=3)
        # el perfil (x=hacia fuera, y=altura) se pone de pie
        o.rotation_euler = (pi / 2, 0, pi / 2 * sy); o.location = (sx * 11.6, sy * 14.4, 0)
    bpy.ops.mesh.primitive_cylinder_add(radius=.75, depth=21, location=(0, sy * 23.2, -1.2), rotation=(0, pi / 2, 0), vertices=48)
    bpy.context.object.data.materials.append(M["steel"]); bpy.ops.object.shade_smooth_by_angle()
# corona de cuerda
kn = extrude(gear_poly(42, 3.1, .34, .52), 0, 3.4, M["case"], "CoronaCuerda", .3, res=2); kn.rotation_euler = (0, pi / 2, 0); kn.location = (21.6, 0, .4)
bpy.ops.mesh.primitive_cylinder_add(radius=1.7, depth=2.4, location=(19.4, 0, .4), rotation=(0, pi / 2, 0), vertices=64)
bpy.context.object.data.materials.append(M["steel"])

# ------------------------------------------------------------------ banco de trabajo
GZ = -4.75
bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, GZ)); bpy.context.object.data.materials.append(M["slate"])
def loose_wheel(x, y, n, r, arms, m, tilt=(0, 0)):
    e = empty((x, y), "Suelta"); e.location.z = GZ + .02
    extrude(spokes(gear_poly(n, r, .34), r - .85, .8, arms, .55, .4), .0, .3, M[m], "S", .035, parent=e)
    extrude(circ(0, 0, .3, 16), -.0, 1.6, M["steel"], "S", .04, parent=e); extrude(gear_poly(9, .6, .3, .5), .3, 1.1, M["black"], "S", .02, parent=e)
    e.rotation_euler = (*tilt, random.random())
loose_wheel(30, -13, 72, 4.6, 5, "wheel"); loose_wheel(36.5, -6.5, 60, 3.4, 4, "wheel"); loose_wheel(-31, 16, 66, 4.2, 5, "wheel"); loose_wheel(27, -22, 48, 2.6, 4, "wheel")
def loose_screw(x, y, rz, r=.85, m="blue"):
    pr = [(0, 0), (r * .93, 0), (r, -.07), (r, -.5), (r * .5, -.52), (r * .5, -2.6), (r * .35, -2.8), (0, -2.8)]
    o = lathe(pr, M[m], "TS", (x, y, GZ + r * .75), 48); o.rotation_euler = (0, rad(96), rz)
for x, y, a in ((25.5, -15.5, .4), (28.2, -5.5, 2.2), (33, -18.5, 4.0), (-27, 9, 1.0), (-29.5, 5.5, 3.0), (22.5, -25, 5.2)): loose_screw(x, y, a)
for x, y in ((24.2, -9.6), (31.8, -7.6), (-25.4, 13.6), (30, -19.5)):
    lathe([(.18, 0), (.18, .3), (.5, .42), (.85, .42), (.95, .3), (.95, 0)], M["ruby"], "RS", (x, y, GZ + .02), 48, closed=True)
# pinzas de relojero, desenfocadas al fondo
for s in (1, -1):
    tw = Polygon([(0, 0), (22, 1.1), (60, 2.6), (95, 2.2), (95, 3.4), (60, 4.2), (22, 2.4), (0, .45)]) if s > 0 else Polygon([(0, 0), (22, -1.1), (60, -2.6), (95, -2.2), (95, -3.4), (60, -4.2), (22, -2.4), (0, -.45)])
    o = extrude(tw, 0, 1.6, M["steel"], "Pinza", .25, res=2); o.location = (-26, 33, GZ + .85); o.rotation_euler.z = rad(24)

# ------------------------------------------------------------------ animación mecánica
HB = 0.60; AMP = rad(155)          # volante: 0,6 Hz (cámara lenta)
def balance_angle(t): return AMP * sin(2 * pi * HB * t + .6)
def ticks(t):                      # nº de pasos (con transición rápida) hasta t
    ph = (2 * pi * HB * t + .6) / pi; n = math.floor(ph); fr = (ph - n) / (2 * HB) ** 0
    w = .13; e = min(1, fr / w); return n - 1 + (e * e * (3 - 2 * e)) + (0.06 * sin(e * pi) if e < 1 else 0)
def pose(fr, key=True):
    t = fr / FPS; k = ticks(t); esc = -k * 2 * pi / 30
    rots = [(bal, balance_angle(t)), (wE, esc + .06), (wF, -esc * 8 / 60), (wT, esc * 8 / 60 * 9 / 66), (wC, -esc * 8 / 60 * 9 / 66 * 9 / 80), (bar, esc * .0002)]
    side = -1 if math.floor(k + .5) % 2 else 1; fk = k - math.floor(k); s0 = 1 if math.floor(k) % 2 == 0 else -1
    rots.append((anc, dirE + rad(5.5) * (s0 * (1 - 2 * fk))))
    for o, a in rots:
        o.rotation_euler.z = a
        if key: o.keyframe_insert("rotation_euler", index=2, frame=fr)
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
t0, nfr = SHOTS[A.shot]; f0 = int(t0 * FPS)
for f in range(f0 - 1, f0 + nfr + 3): pose(f)

# ------------------------------------------------------------------ luz
W = bpy.data.worlds.new("W"); S.world = W; W.use_nodes = True
bg = W.node_tree.nodes["Background"]; g = N(W.node_tree)
nz = g.xyz(g.new("ShaderNodeTexCoord").outputs["Generated"])[2]
cr = g.new("ShaderNodeValToRGB"); g.link(nz, cr.inputs[0])
cr.color_ramp.elements[0].color = (.012, .010, .009, 1); cr.color_ramp.elements[1].color = (.045, .055, .075, 1)
g.link(cr.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .9

def softbox(name, loc, target, sx, sy, power, color, spread=180, grad=True):
    l = bpy.data.lights.new(name, "AREA"); l.shape = "RECTANGLE"; l.size = sx; l.size_y = sy; l.energy = power; l.color = color; l.spread = rad(spread)
    if grad:                                   # caída suave hacia los bordes, como un difusor real
        l.use_nodes = True; n = N(l.node_tree); em = [x for x in l.node_tree.nodes if x.type == "EMISSION"][0]
        u, v, _ = n.xyz(n.new("ShaderNodeNewGeometry").outputs["Parametric"])
        par = lambda c: n.math("MULTIPLY", n.math("MULTIPLY", c, n.math("SUBTRACT", 1.0, c)), 4.0)
        n.link(n.math("ADD", n.math("MULTIPLY", n.math("POWER", n.math("MULTIPLY", par(u), par(v)), 1.3), 1.6), .05), em.inputs["Strength"])
    o = bpy.data.objects.new(name, l); COL.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return o
WARM, COOL, NEU = (1, .80, .60), (.68, .82, 1), (1, .95, .89)
key = softbox("Principal", (-38, 34, 58), (0, 0, 2), 46, 30, 62000, NEU)
strip = softbox("Tira", (48, 22, 34), (0, 0, 2), 8, 70, 34000, WARM)
rim_l = softbox("Contra", (10, 72, 26), (0, 0, 2), 70, 14, 46000, COOL)
low = softbox("Rasante", (-60, -30, 14), (0, 0, 3), 10, 40, 11000, WARM)
front = softbox("Frontal", (14, -62, 74), (0, 0, 2), 34, 12, 15000, NEU)
def lamp_key(o, attr, seq):
    for f, v in seq: setattr(o, attr, v); o.keyframe_insert(attr, frame=f)

# ------------------------------------------------------------------ cámaras
cam = bpy.data.cameras.new("Cam"); co = bpy.data.objects.new("Cam", cam); COL.objects.link(co); S.camera = co
cam.clip_start = .1; cam.clip_end = 3000; cam.dof.use_dof = True; cam.dof.aperture_blades = 9; cam.dof.aperture_rotation = .2
def ease(u): return u * u * (3 - 2 * u)
def lerp(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b))
#            lente, pos0, pos1, mira0, mira1, foco0, foco1, radio de apertura0/1
SH = {
 "A": dict(lens=75, p=((-15.5, -21.5, 13.2), (-8.6, -22.8, 11.4)), a=((-7.2, -6.4, 3.7), (-5.4, -6.0, 3.6)), f=((-6.6, -8.4, 3.9), (-5.7, -7.6, 3.9)), r=(.30, .30)),
 "B": dict(lens=80, p=((-7.5, -20.5, 12.8), (5.2, -20.0, 11.2)), a=((-1.6, -4.4, 2.2), (3.0, -1.2, 2.5)), f=((-1.9, -4.9, 2.0), (3.0, -2.2, 3.2)), r=(.26, .28)),
 "C": dict(lens=62, p=((4.0, -30.0, 24.0), (37.0, -80.0, 70.0)), a=((-.5, -1.5, 3.0), (2.4, -4.0, -2.0)), f=((-1.5, -5, 3.6), (0, -4, 4.0)), r=(.42, .75)),
}[A.shot]
for f in range(f0 - 1, f0 + nfr + 3):
    u = (f - f0) / (nfr - 1); w = ease(max(0, min(1, u))) if A.shot == "C" else u
    p = Vector(lerp(*SH["p"], w)); a = Vector(lerp(*SH["a"], w)); fo = Vector(lerp(*SH["f"], w))
    co.location = p; q = (a - p).to_track_quat("-Z", "Y"); co.rotation_euler = q.to_euler("XYZ")
    cam.dof.focus_distance = (fo - p).dot((a - p).normalized())
    ra = SH["r"][0] + (SH["r"][1] - SH["r"][0]) * w; cam.dof.aperture_fstop = SH["lens"] * 1e-3 / (2 * ra)
    co.keyframe_insert("location", frame=f); co.keyframe_insert("rotation_euler", frame=f)
    cam.dof.keyframe_insert("focus_distance", frame=f); cam.dof.keyframe_insert("aperture_fstop", frame=f)
cam.lens = SH["lens"]
# la luz también se mueve: barridos lentos que hacen vivir el metal
f1 = f0 + nfr
def sweep(o, a, b, target=(0, 0, 2)):
    for f, l in ((f0, a), (f1, b)):
        o.location = l; o.rotation_euler = (Vector(target) - Vector(l)).to_track_quat("-Z", "Y").to_euler()
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
if A.shot == "A": sweep(key, (-60, 20, 50), (-22, 44, 58)); sweep(strip, (50, 40, 22), (48, 6, 40))
if A.shot == "B": sweep(key, (-48, 30, 52), (-16, 46, 58)); sweep(strip, (52, 34, 26), (44, 0, 42))
if A.shot == "C": key.data.energy = 56000; front.data.energy = 8000; sweep(key, (-44, 30, 56), (-48, 34, 58)); sweep(strip, (50, 30, 30), (46, 8, 40))

# ------------------------------------------------------------------ render
S.render.engine = "CYCLES"; cy = S.cycles; cy.device = "CPU"
cy.samples = A.spp; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .07; cy.adaptive_min_samples = 10
cy.use_denoising = True; cy.denoiser = "OPENIMAGEDENOISE"; cy.denoising_input_passes = "RGB_ALBEDO_NORMAL"; cy.denoising_prefilter = "FAST"
cy.max_bounces = 5; cy.diffuse_bounces = 1; cy.glossy_bounces = 4; cy.transmission_bounces = 4
cy.sample_clamp_indirect = 6; cy.caustics_reflective = False; cy.caustics_refractive = False; cy.blur_glossy = .6
S.render.use_persistent_data = True; S.render.use_motion_blur = True; S.render.motion_blur_shutter = .45
S.render.fps = FPS; S.render.resolution_x, S.render.resolution_y = map(int, A.res.split("x")); S.render.resolution_percentage = 100
S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = 0.0
S.render.image_settings.file_format = "PNG"; S.render.image_settings.color_depth = "16"
os.makedirs(A.out, exist_ok=True)
if A.save: set_spring(balance_angle(f0 / FPS)); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A.save))
a, b, *st = [int(x) for x in A.frames.replace(":", "-").split("-")]
for i in range(a, b + 1, st[0] if st else 1):
    fp = os.path.join(A.out, f"{A.shot}_{i:04d}.png")
    if os.path.exists(fp): continue
    f = f0 + i - 1; set_spring(balance_angle(f / FPS)); S.frame_set(f); S.render.filepath = fp
    t = time.time(); print("SETUP", flush=True) if i == a else None; bpy.ops.render.render(write_still=True); print(f"FRAME {A.shot}{i} {time.time()-t:.1f}s", flush=True)
