# ============================================================================
#  ANIMACJA SYSTEMU SCIENNEGO 1:64  (Blender 5.2, silnik Cycles)
#  Buduje cala scene z plikow ../stl, wiec po zmianie modelu wystarczy
#  wyeksportowac STL-e i odpalic skrypt jeszcze raz.
#
#  Zapis samej sceny:   blender -b -P animacja.py -- --blend animacja.blend
#  Klatki testowe:      blender -b -P animacja.py -- --klatki 40,130 --out /tmp/k_
#  Fragment animacji:   blender -b -P animacja.py -- --od 1 --do 96 --out /tmp/k_
#
#  Uklad jak w system.scad: x wzdluz sciany, y od sciany do widza, z w gore.
#  1 jednostka Blendera = 10 mm.
# ============================================================================
import bpy, sys, os, math, argparse
from mathutils import Matrix, Vector

args = argparse.ArgumentParser()
args.add_argument("--blend"); args.add_argument("--klatki"); args.add_argument("--out", default="/tmp/k_")
args.add_argument("--od", type=int); args.add_argument("--do", type=int)
args.add_argument("--probki", type=int, default=6); args.add_argument("--skala", type=int, default=100)
args.add_argument("--watki", type=int, default=0)
A = args.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])

FPS, CZAS = 24, 14.5
MM = 0.1
STL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "stl")

# wymiary z system.scad
Z_SZYNY, Y_DNO, DNO, SKOK = 9.2, 7.6, 2.4, 4.5
OTWOR_Z = 6.0
RZAD = 55                                   # odstep szyn w pionie

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.context.preferences.edit.keyframe_new_interpolation_type = "BEZIER"

# ---------------------------------------------------------------------------
#  MATERIALY
# ---------------------------------------------------------------------------
def material(nazwa, rgb, rough=0.55, metal=0.0, emis=0.0, faza=0.0):
    m = bpy.data.materials.new(nazwa); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emis:
        b.inputs["Emission Color"].default_value = (*rgb, 1); b.inputs["Emission Strength"].default_value = emis
    if faza:                                # zaokragla krawedzie tylko w swietle, bez zmiany siatki
        n = nt.nodes.new("ShaderNodeBevel"); n.samples = 2; n.inputs["Radius"].default_value = faza
        nt.links.new(n.outputs["Normal"], b.inputs["Normal"])
    m.diffuse_color = (*rgb, 1)
    return m

CZARNY = material("PLA czarny", (0.018, 0.019, 0.022), 0.5, faza=0.05)
BIALY  = material("PLA bialy", (0.80, 0.78, 0.73), 0.55, faza=0.05)
POMAR  = material("PLA pomaranczowy", (0.80, 0.16, 0.02), 0.5, faza=0.05)
STAL   = material("wkret", (0.75, 0.75, 0.76), 0.25, 1.0)
SZYBA  = material("szyba", (0.01, 0.014, 0.02), 0.06)
OPONA  = material("opona", (0.012, 0.012, 0.012), 0.85)
FELGA  = material("felga", (0.80, 0.80, 0.82), 0.22, 1.0)
LAMPA  = material("lampa", (1.0, 0.93, 0.75), 0.2, emis=1.2)
TYLNA  = material("tylna", (0.7, 0.01, 0.01), 0.2, emis=0.6)
SCIANA = material("sciana", (0.115, 0.195, 0.215), 0.9)

# ---------------------------------------------------------------------------
#  BRYLY
# ---------------------------------------------------------------------------
def dodaj(nazwa, mesh, mat=None, rodzic=None):
    o = bpy.data.objects.new(nazwa, mesh); sc.collection.objects.link(o)
    if mat: 
        if mesh.materials: o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = mat
        else: mesh.materials.append(mat)
    if rodzic: o.parent = rodzic
    return o

SIATKI = {}
def z_stl(nazwa):
    """Wczytuje STL (lezy plecami na stole) i stawia go tak, jak wisi na scianie."""
    if nazwa not in SIATKI:
        bpy.ops.wm.stl_import(filepath=os.path.join(STL, nazwa + ".stl"))
        o = bpy.context.selected_objects[0]; me = o.data
        me.transform(Matrix.Scale(MM, 4) @ Matrix.Rotation(math.radians(-90), 4, "X"))
        bpy.data.objects.remove(o); SIATKI[nazwa] = me
    return SIATKI[nazwa]

def czesc(nazwa, mat):
    o = dodaj(nazwa, z_stl(nazwa).copy(), mat); return o

def pryzmat(nazwa, pkt, szer, mat, faza=0.0, rodzic=None):
    """Profil boczny (x, z) w mm wyciagniety na szerokosc wzdluz y."""
    n = len(pkt); v = [(x*MM, s*szer/2*MM, z*MM) for s in (-1, 1) for x, z in pkt]
    f = [tuple(range(n)), tuple(range(2*n - 1, n - 1, -1))] + [(i + n, (i+1) % n + n, (i+1) % n, i) for i in range(n)]
    me = bpy.data.meshes.new(nazwa); me.from_pydata(v, [], f); me.update()
    o = dodaj(nazwa, me, mat, rodzic); napraw(me)
    if faza: fazuj(o, faza)
    return o

def napraw(me):
    import bmesh
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free()

def fazuj(o, mm, seg=3):
    m = o.modifiers.new("faza", "BEVEL"); m.width = mm*MM; m.segments = seg; m.limit_method = "ANGLE"
    for p in o.data.polygons: p.use_smooth = True
    m.harden_normals = True

def walec(nazwa, r, h, mat, os_="Y", r2=None, faza=0, rodzic=None, wierz=40):
    bpy.ops.mesh.primitive_cone_add(vertices=wierz, radius1=r*MM, radius2=(r if r2 is None else r2)*MM, depth=h*MM)
    o = bpy.context.object; o.name = nazwa
    o.data.transform(Matrix.Rotation(math.radians(90), 4, "X") if os_ == "Y" else Matrix.Identity(4))
    o.data.materials.append(mat); fazuj(o, faza or 0.05, 2)
    if rodzic: o.parent = rodzic
    return o

def pudlo(nazwa, wym, poz, mat, rodzic, faza=0.4):
    x, z = wym[0]/2, wym[2]/2
    o = pryzmat(nazwa, [(-x, -z), (x, -z), (x, z), (-x, z)], wym[1], mat, faza, rodzic)
    o.location = Vector(poz)*MM; return o

def auto(nazwa, rgb, spoiler=False, pasy=False):
    """Zmyslone coupe w skali 1:64: 72 x 29 x 21 mm, przod w +x, spod kol w z = 0."""
    a = bpy.data.objects.new(nazwa, None); sc.collection.objects.link(a)
    lak = material(nazwa + " lakier", rgb, 0.22, 0.25)
    lak.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = 0.8
    k = pryzmat("karoseria", [(-35, 3.2), (-36, 8), (-35, 12.6), (-30, 13.8), (-10, 14), (12, 13.6), (30, 11.4),
                              (35, 9.4), (36, 6), (35, 3.2)], 28, lak, 1.8, a)
    for x in (-22, 22):                      # nadkola
        c = walec("nadkole", 6.5, 40, OPONA, rodzic=a); c.location = (x*MM, 0, 5.6*MM)
        c.hide_render = True; c.hide_viewport = True
        b = k.modifiers.new("nadkole", "BOOLEAN"); b.object = c; b.operation = "DIFFERENCE"; b.solver = "EXACT"
    # kabina: ostroslup sciety
    d, g = [(-26, -12.4), (13, -12.4), (13, 12.4), (-26, 12.4)], [(-15, -9.6), (2, -9.6), (2, 9.6), (-15, 9.6)]
    me = bpy.data.meshes.new("kabina")
    me.from_pydata([(x*MM, y*MM, 13.2*MM) for x, y in d] + [(x*MM, y*MM, 20.4*MM) for x, y in g], [],
                   [(3, 2, 1, 0), (4, 5, 6, 7)] + [(i, (i+1) % 4, (i+1) % 4 + 4, i + 4) for i in range(4)])
    fazuj(dodaj("kabina", me, SZYBA, a), 1.4)
    pudlo("dach", (17.5, 19.6, 1.3), (-6.5, 0, 20.4), lak, a, 0.6)
    for s in (-1, 1):                        # slupki B
        p = pudlo("slupek", (2.2, 0.8, 8), (-8, s*11.15, 16.9), lak, a, 0.2); p.rotation_euler.x = s*math.radians(21)
    for x in (-22, 22):
        for s in (-1, 1):
            w = walec("opona", 5.6, 5, OPONA, faza=0.7, rodzic=a); w.location = (x*MM, s*11.9*MM, 5.6*MM)
            f = walec("felga", 3.9, 5.3, FELGA, faza=0.3, rodzic=a); f.location = w.location
            r = walec("felga srodek", 3.1, 5.4, OPONA, faza=0.1, rodzic=a); r.location = w.location
            for i in range(5):
                r = pudlo("ramie", (6.6/2, 5.5, 0.9), (0, 0, 0), FELGA, a, 0.1)
                k_ = math.radians(72*i + 18)
                r.rotation_euler.y = -k_; r.location = ((x + 1.7*math.cos(k_))*MM, s*11.9*MM, (5.6 + 1.7*math.sin(k_))*MM)
    for s in (-1, 1):
        pudlo("reflektor", (1.6, 6, 1.9), (34.8, s*9, 8.6), LAMPA, a, 0.3)
        pudlo("lampa tyl", (1.2, 8, 1.8), (-35.4, s*8.5, 9.6), TYLNA, a, 0.3)
    pudlo("grill", (1.2, 20, 1.8), (35.3, 0, 5.2), OPONA, a, 0.2)
    pudlo("prog", (30, 28.6, 1.6), (0, 0, 3.4), OPONA, a, 0.3)
    if spoiler:
        for s in (-1, 1): pudlo("wspornik", (2.4, 1, 3.6), (-31, s*9, 15), OPONA, a, 0.2)
        pudlo("skrzydlo", (6, 27, 1), (-32, 0, 17), lak, a, 0.3)
    if pasy:
        for s in (-1, 1): pudlo("pas", (17, 3, 1.4), (-6.5, s*3, 20.55), BIALY, a, 0.1)
    return a

def wkret(nazwa):
    w = bpy.data.objects.new(nazwa, None); sc.collection.objects.link(w)
    walec("trzpien", 1.9, 24, STAL, rodzic=w).location = (0, -13*MM, 0)
    l = walec("leb", 2.1, 2.1, STAL, r2=4.0, rodzic=w); l.data.transform(Matrix.Rotation(math.radians(180), 4, "X"))
    l.location = (0, -1.05*MM, 0)
    for r in (0, 90):
        k = pudlo("krzyz", (4.4, 0.3, 0.9), (0, 0.02, 0), OPONA, w, 0.05); k.rotation_euler.y = math.radians(r)
    return w

# ---------------------------------------------------------------------------
#  ANIMACJA: pozycje w mm, czas w sekundach
# ---------------------------------------------------------------------------
def klucz(o, t, poz=None, obr=None):
    f = 1 + t*FPS
    if poz is not None: o.location = Vector(poz)*MM; o.keyframe_insert("location", frame=f)
    if obr is not None: o.rotation_euler = [math.radians(a) for a in obr]; o.keyframe_insert("rotation_euler", frame=f)

def pokaz_od(o, t):
    """Niewidoczne az do chwili t (razem z dziecmi)."""
    for x in [o, *o.children_recursive]:
        if x.hide_render and not x.animation_data: continue      # nadkola zostaja ukryte
        x.hide_render = True;  x.keyframe_insert("hide_render", frame=0)
        x.hide_render = False; x.keyframe_insert("hide_render", frame=round(1 + t*FPS))

def montuj_szyne(z, t):
    s = czesc("szyna_176", CZARNY); pokaz_od(s, t)
    klucz(s, t, (0, 190, z)); klucz(s, t + 0.9, (0, 0, z))
    for i, x in enumerate((22, 154)):
        w = wkret("wkret"); t0 = t + 0.75 + 0.2*i; pokaz_od(w, t0)
        klucz(w, t0, (x, 110, z + OTWOR_Z), (0, 0, 0)); klucz(w, t0 + 0.45, (x, 28, z + OTWOR_Z), (0, 0, 0))
        klucz(w, t0 + 1.15, (x, 4.5, z + OTWOR_Z), (0, 1080, 0))
    return s

def zawies(o, x, z, t, wolno=1.0):
    """Tak jak w realu: przyloz wyzej, dosun do sciany, opusc o SKOK."""
    z0 = z - Z_SZYNY; pokaz_od(o, t)
    klucz(o, t, (x, 120, z0 + 34)); klucz(o, t + 0.75*wolno, (x, 16, z0 + SKOK + 3))
    klucz(o, t + 1.05*wolno, (x, 0.05, z0 + SKOK + 0.4)); klucz(o, t + 1.2*wolno, (x, 0.05, z0 + SKOK + 0.4))
    klucz(o, t + 1.45*wolno, (x, 0, z0))
    return t + 1.45*wolno

def postaw(a, x, z, t, przodem=False):
    y = Y_DNO + (41 if przodem else 18.2); zk = z - Z_SZYNY + DNO; pokaz_od(a, t)
    ob = (0, 0, 90 if przodem else 180)
    klucz(a, t, (x, y + 90, zk + 50) if przodem else (x, y + 60, zk + 60), ob); klucz(a, t + 0.55, (x, y, zk + 9), ob)
    klucz(a, t + 0.72, (x, y, zk), ob); klucz(a, t + 0.82, (x, y, zk + 1.6), ob); klucz(a, t + 0.92, (x, y, zk), ob)

# srodkowa szyna + pierwsza polka (pomaranczowa: to na niej pokazujemy hak)
Z1 = RZAD
montuj_szyne(Z1, 0.1)
p1 = czesc("polka", POMAR)
zawies(p1, 132.5, Z1, 3.3, wolno=1.7)                     # do ok. 5.8 s, prawy bok rowno z koncem szyny
klucz(p1, 7.0, (132.5, 0, Z1 - Z_SZYNY)); klucz(p1, 8.1, (44, 0, Z1 - Z_SZYNY))     # przesuniecie w bok
p2 = czesc("polka", BIALY); zawies(p2, 132.5, Z1, 7.6)
postaw(auto("a1", (0.62, 0.012, 0.02), spoiler=True), 44, Z1, 8.4)
postaw(auto("a2", (0.02, 0.10, 0.50)), 132.5, Z1, 8.65)

# dol: cztery auta przodem
montuj_szyne(0, 8.6)
for i, (rgb, mat) in enumerate([((0.85, 0.42, 0.0), BIALY), ((0.02, 0.28, 0.24), BIALY),
                                ((0.55, 0.56, 0.58), BIALY), ((0.62, 0.012, 0.02), BIALY)]):
    x = 154 - 44*i
    zawies(czesc("polka_przod", mat), x, 0, 10.3 + 0.18*i, 0.8)
    postaw(auto(f"b{i}", rgb, spoiler=i == 2, pasy=i == 0), x, 0, 11.5 + 0.18*i, przodem=True)
# gora: tabliczka i auto
montuj_szyne(2*RZAD, 8.9)
zawies(czesc("tabliczka", POMAR), 132.5, 2*RZAD, 10.6, 0.8)
zawies(czesc("polka", BIALY), 44, 2*RZAD, 10.8, 0.8)
postaw(auto("c1", (0.03, 0.03, 0.035), pasy=True), 44, 2*RZAD, 12.0)

# ---------------------------------------------------------------------------
#  OTOCZENIE, SWIATLO, KAMERA
# ---------------------------------------------------------------------------
bpy.ops.mesh.primitive_plane_add(size=400, location=(8.8, 0, 6), rotation=(math.radians(-90), 0, 0))
bpy.context.object.name = "sciana"; bpy.context.object.data.materials.append(SCIANA)

w = bpy.data.worlds.new("tlo"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.75, 0.82, 0.9, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.35

def swiatlo(nazwa, poz, cel, moc, rozmiar, kolor):
    l = bpy.data.lights.new(nazwa, "AREA"); l.energy = moc; l.size = rozmiar; l.color = kolor
    o = bpy.data.objects.new(nazwa, l); sc.collection.objects.link(o)
    o.location = poz; o.rotation_euler = (Vector(cel) - Vector(poz)).to_track_quat("-Z", "Y").to_euler()
swiatlo("glowne", (30, 28, 34), (9, 0, 6), 9000, 12, (1, 0.94, 0.86))
swiatlo("wypelnienie", (-22, 34, 8), (9, 0, 6), 3000, 20, (0.82, 0.9, 1))

cel = bpy.data.objects.new("cel kamery", None); sc.collection.objects.link(cel)
kam = bpy.data.objects.new("kamera", bpy.data.cameras.new("kamera")); sc.collection.objects.link(kam); sc.camera = kam
kam.data.lens = 40; kam.data.sensor_fit = "VERTICAL"; kam.data.sensor_height = 36; kam.data.clip_end = 1000
t = kam.constraints.new("TRACK_TO"); t.target = cel; t.track_axis = "TRACK_NEGATIVE_Z"; t.up_axis = "UP_Y"
def ujecie(czas, skad, na_co): klucz(kam, czas, skad); klucz(cel, czas, na_co)
ujecie(0.0,  (215, 460, 150), (88, 0, 60))
ujecie(2.5,  (190, 430, 140), (88, 0, 60))
ujecie(3.9,  (262, 58, 82),   (170, 14, 63))      # zblizenie z boku: widac profil szyny i hak
ujecie(6.2,  (256, 50, 76),   (170, 14, 61))
ujecie(7.6,  (170, 440, 135), (88, 0, 62))
ujecie(9.2,  (150, 430, 130), (88, 10, 62))
ujecie(11.8, (215, 500, 165), (82, 14, 60))
ujecie(CZAS, (160, 490, 145), (82, 14, 60))

# ---------------------------------------------------------------------------
#  RENDER
# ---------------------------------------------------------------------------
sc.frame_start, sc.frame_end = 1, int(CZAS*FPS); sc.render.fps = FPS
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 720, 1280, A.skala
sc.render.engine = "CYCLES"; c = sc.cycles
c.device = "CPU"; c.samples = A.probki; c.use_adaptive_sampling = True; c.adaptive_threshold = 0.05
c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.caustics_reflective = c.caustics_refractive = False
try: c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"
except Exception as e: print("BRAK ODSZUMIANIA:", e); c.use_denoising = False
sc.render.use_persistent_data = True
if A.watki: sc.render.threads_mode = "FIXED"; sc.render.threads = A.watki
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = 0.5
sc.render.image_settings.file_format = "PNG"

if A.blend: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A.blend), compress=True)
if A.klatki:
    for f in map(int, A.klatki.split(",")):
        sc.frame_set(f); sc.render.filepath = f"{A.out}{f:04d}.png"; bpy.ops.render.render(write_still=True)
elif A.od:
    sc.frame_start, sc.frame_end = A.od, A.do; sc.render.filepath = A.out; bpy.ops.render.render(animation=True)
