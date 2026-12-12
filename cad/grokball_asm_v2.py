#!/usr/bin/env python3
"""Grokball V2 — PHASE 2 : assemblage complet (STEP/GLB), STL par pièce, éclaté, coupe, collisions.
HYP marquées. mm. Repère : z=0 pose, Z = axe pivot, az0 = avant = +Y, az90 = +X. Rien de /workspace/sphere-70mm/.
Usage : /workspace/cad-venv-g2/bin/python cad/grokball_asm_v2.py
"""
import math, os, json
import cadquery as cq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
STL = os.path.join(HERE, "stl"); os.makedirs(STL, exist_ok=True)
S, C, rad = math.sin, math.cos, math.radians
Ro, Ri, zc, TILT = 57.5, 55.0, 46.0, 25.0
n = (0.0, C(rad(TILT)), S(rad(TILT))); u = (0.0, -S(rad(TILT)), C(rad(TILT)))
R_gin = 55.5
disp_back_d = R_gin - 13.9 - 2.57; disp_front_d = R_gin - 13.9
hb_F = disp_back_d - 2.2; hb_B = hb_F - 1.2
def w(d, s, x=0.0): return (-x, d*n[1] + s*u[1], zc + d*n[2] + s*u[2])
def fplane(d, s, x=0.0): return cq.Plane(origin=w(d, s, x), xDir=(-1, 0, 0), normal=n)
def sph(r): return cq.Workplane("XY").sphere(r).translate((0, 0, zc))
def zb(z0, z1): return cq.Workplane("XY").box(400, 400, z1-z0, centered=(True, True, False)).translate((0, 0, z0))
def cyl(r, z0, z1, x=0, y=0): return cq.Workplane("XY").center(x, y).circle(r).extrude(z1-z0).translate((0, 0, z0))
def ann(r0, r1, z0, z1): return cq.Workplane("XY").circle(r1).circle(r0).extrude(z1-z0).translate((0, 0, z0))
def polar(r, a): return (r*S(rad(a)), r*C(rad(a)))
def box(x0, x1, y0, y1, z0, z1): return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
def sub(a, b): return tuple(p-q for p, q in zip(a, b))
def add(a, b, k=1.0): return tuple(p+k*q for p, q in zip(a, b))
def nrm(v): L = math.sqrt(sum(c*c for c in v)); return tuple(c/L for c in v)
def rod(pts, r):
    out = None
    for p, q in zip(pts[:-1], pts[1:]):
        dv = sub(q, p); L = math.sqrt(sum(c*c for c in dv)); dn = nrm(dv)
        ref = (0, 0, 1) if abs(dn[2]) < 0.9 else (1, 0, 0)
        xd = nrm((dn[1]*ref[2]-dn[2]*ref[1], dn[2]*ref[0]-dn[0]*ref[2], dn[0]*ref[1]-dn[1]*ref[0]))
        seg = cq.Workplane(cq.Plane(origin=p, xDir=xd, normal=dn)).circle(r).extrude(L)
        out = seg if out is None else out.union(seg)
    for p in pts[1:-1]: out = out.union(cq.Workplane("XY").sphere(r).translate(p))
    return out
def plen(pts): return sum(math.dist(p, q) for p, q in zip(pts[:-1], pts[1:]))

HYP = []; P = []; PINS = ((40, 11.0), (320, 11.0), (0, 15.5))  # (nom, forme, couleur hex, groupe, matiere)
def part(name, wp, col, grp, mat): P.append((name, wp, col, grp, mat))

# ---------------- coques
shell = sph(Ro).cut(sph(Ri))
window = cq.Workplane(cq.Plane(origin=(0, 0, zc), xDir=(-1, 0, 0), normal=n)).circle(28.0).extrude(70)
cols_az = (60, 135, 225, 300); R_COL = 52.0   # colonnes de fixation coque tête : hors zone antenne (jonction coque z<=69,4)
head = shell.intersect(zb(38.0, 200)).cut(window)
for a in cols_az:
    x, y = polar(R_COL, a); head = head.union(cyl(2.2, 40.0, 75.0, x, y).intersect(sph(Ro)))
for a in cols_az:
    x, y = polar(R_COL, a); head = head.cut(cyl(1.6, 39.9, 44.0, x, y))
for a, rr in PINS:  # 3 pions PETG de la carte micros (moitie avant), thermo-sertis
    x, y = polar(rr, a); head = head.union(cyl(0.75, 96.7, 102.0, x, y).intersect(sph(Ri+0.5)))
head = head.cut(cyl(5.6, 95, 110))
for a in (45, 135, 225, 315):
    x, y = polar(14.6, a); head = head.cut(cyl(0.5, 95, 110, x, y))
HYP.append("coque tete fixee par 4 colonnes PETG O4,4 (az 60/135/225/300, r52) + inserts M2 en pied z40-44 ; jonction coque z<=69,4 (hors zone antenne)")
part("coque-tete", head, "#ECE8DE", "head", "PETG/PLA peint mat non metallise")
glass = sph(Ro+0.5).cut(sph(R_gin)).intersect(window)
part("verre-face", glass, "#141518", "head", "PMMA fume")
base = shell.intersect(zb(0, 36.8)).union(cyl(40, 0, 2.5).intersect(sph(Ro)))
bb_holes = [polar(35.5, a) for a in (55, 125, 235, 305)]
for x, y in bb_holes: base = base.union(cyl(3.0, 2.5, 8.7, x, y).intersect(sph(Ro)))
for x, y in bb_holes: base = base.cut(cyl(1.6, 4.7, 8.71, x, y))
base = base.cut(cyl(25.0, -1, 2.0))  # poche du lest
base = base.cut(box(-4.8, 4.8, -60, -38, 11.53-1.7, 11.53+1.7))  # USB-C
for zs in (15.0, 18.7, 22.4, 26.1, 29.8): base = base.cut(box(-20.1, 20.1, 30, 62, zs, zs+1.2))
part("coque-base", base, "#2E3135", "base", "PETG")
part("filet-lumineux", shell.intersect(zb(36.8, 38.0)), "#1A1B1E", "base", "PMMA fume translucide")
part("lest-acier", cyl(25.0, 0, 2.0), "#6E7076", "base", "acier")
HYP.append("lest acier O50x2 (~31 g) dans une poche du plancher (plancher PETG integre a la coque de base)")

# ---------------- tete : ecran, camera, berceau, carte
part("ecran-ND018", cq.Workplane(fplane(disp_back_d, -3.35)).box(47.10, 48.15, 2.57, centered=(True, True, False)), "#050506", "head", "module AMOLED")
cam_top = math.sqrt(R_gin**2 - (23.4+4)**2 - 16) - 0.1; cam_back = cam_top - 5.0
cam = cq.Workplane(fplane(cam_back, 23.4)).box(8, 8, 5, centered=(True, True, False))
part("camera", cam, "#202022", "head", "module camera")
HYP.append("camera 8x8x5 : dessus a %.2f du centre (coin a 0,1 du verre), dos a %.2f : jeu %.2f devant l'ecran" % (cam_top, cam_back, cam_back - disp_front_d))
crad = cq.Workplane(fplane(hb_F, -3.35)).rect(51.1, 52.15).extrude(disp_front_d - hb_F)
crad = crad.cut(cq.Workplane(fplane(hb_F - 1, -3.35)).box(47.5, 48.55, 10, centered=(True, True, False)))
crad = crad.cut(cq.Workplane(fplane(cam_back - 0.5, 23.4)).box(9, 9, 8, centered=(True, True, False)))
crad = crad.intersect(sph(Ri - 0.3)).intersect(zb(38.3, 200))
part("berceau-ecran", crad, "#111214", "head", "PETG noir")
hole_pts = [(19.5*C(rad(a)), 19.5*S(rad(a))) for a in (45, 135, 225, 315)]
sp = None
for hx, hy in hole_pts:
    s_ = cq.Workplane(fplane(hb_F, hy, -hx)).circle(2.0).circle(1.1).extrude(2.2); sp = s_ if sp is None else sp.union(s_)
part("entretoises-carte-tete", sp, "#111214", "head", "nylon")
pl_hb = fplane(hb_B, 0.0)
SPARK = {}
try:
    hs = cq.importers.importStep(os.path.join(ROOT, "kicad/exports/pcb_head/orbe_head.step")).val().transformShape(pl_hb.rG)
    part("carte-tete-spark", cq.Workplane("XY").add(hs), "#1C2A22", "head", "PCB+composants (spark)"); SPARK["head"] = "STEP spark"
except Exception as e:
    SPARK["head"] = "placeholder (%s)" % e
    part("carte-tete", cq.Workplane(pl_hb).circle(23).extrude(1.2), "#1C2A22", "head", "PCB")
# WROOM-1U absent du STEP spark -> volume a sa position (-1 ; -0,3), face B
part("wroom-1U", cq.Workplane(fplane(hb_B - 3.2, -0.3, -1.0)).box(19.2, 18.0, 3.2, centered=(True, True, False)), "#B8BCC2", "head", "module RF (blindage metal)")
jst_h = None
for sx in (-8.5, 8.5):
    j = cq.Workplane(fplane(hb_B - 4.4, -18.2, sx)).box(8.6, 4.6, 4.4, centered=(True, True, False)); jst_h = j if jst_h is None else jst_h.union(j)
part("jst-pivot-tete-x2", jst_h, "#E8E4D8", "head", "JST-SH 6P")
part("ffc6-tete", cq.Workplane(fplane(hb_B - 2.0, 18.0)).box(8.0, 3.6, 2.0, centered=(True, True, False)), "#E8E4D8", "head", "embase FFC 6P")

# antenne FPC (az180, el40) courbee sur R54,8-55
ra = nrm((0, -C(rad(40)), S(rad(40))))
ant_box = cq.Workplane(cq.Plane(origin=add((0, 0, zc), ra, 54.9), xDir=(1, 0, 0), normal=ra)).box(47, 14.5, 20)
part("antenne-FPC-AIWF019", sph(Ri).cut(sph(Ri - 0.2)).intersect(ant_box), "#C88A2E", "head", "FPC polyimide")
# cable U.FL O1,13 : IPEX (bord +Y du WROOM, x local +5) -> sortie basse de l'antenne
ipx = w(hb_B - 3.2 - 1.2, -0.3 + 9.0 - 2.0, 5.0 - 1.0)
el_b = 40 - math.degrees(7.25 / 54.9)
pb = (0, -54.3*C(rad(el_b)), zc + 54.3*S(rad(el_b)))
cab_pts = [ipx, add(ipx, n, -6.0), add(pb, nrm(sub((0, 0, zc), pb)), 6.0), pb]
L_geo = plen(cab_pts); L_need = L_geo * 1.10 + 2*3.0
std = next(v for v in (50, 80, 100, 150) if v >= L_need)
part("cable-UFL-antenne", rod(cab_pts, 0.565), "#202022", "head", "coax 1,13")
# carte micros + bouton
mic = cyl(16.5, 97.2, 98.2)
for a, rr in PINS:
    x, y = polar(rr, a); mic = mic.cut(cyl(0.8, 97, 99, x, y))
part("carte-micros", mic, "#1C2A22", "head", "PCB")
mm = None
for a in (45, 135, 225, 315):
    x, y = polar(14.3, a)
    m = cq.Workplane("XY").box(3.5, 2.65, 0.98, centered=(True, True, False)).rotate((0, 0, 0), (0, 0, 1), -a + 90).translate((x, y, 97.2 - 0.98))
    mm = m if mm is None else mm.union(m)
part("micros-MEMS-x4", mm, "#B8BCC2", "head", "MEMS")
part("bouton-tact", box(-2.55, 2.55, -2.55, 2.55, 98.2, 99.7), "#B8BCC2", "head", "switch tact")
part("ffc6-micros", box(-4, 4, 9 - 1.8, 9 + 1.8, 95.2, 97.2), "#E8E4D8", "head", "embase FFC 6P")
cap = cyl(5.5, 99.9, 110).intersect(sph(Ro)).union(cyl(7.0, 99.9, 100.4))
part("capuchon-bouton", cap, "#0B0C0E", "head", "PLA/PETG plein, sans insert")
f_a = (0, 9, 95.2); f_b = w(hb_B - 2.0, 18.0)
part("ffc-micros-tete", rod([f_a, add(f_a, (0, 0, -4)), add(f_b, n, -2.0), f_b], 0.6), "#C88A2E", "head", "FFC 6 (simplifiee)")

# ---------------- pivot
plate = ann(15.0, 46.0, 36.8, 38.0).union(ann(44.0, 54.2, 38.0, 40.0)).union(ann(12.0, 15.0, 29.2, 36.8))
plate = plate.cut(cq.Workplane(fplane(30, -3.35)).box(53, 54, 16, centered=(True, True, False)))
plate = plate.cut(cyl(1.5, 36.8, 37.8, -28.0, 0.0))
for a in cols_az:
    x, y = polar(R_COL, a); plate = plate.cut(cyl(1.1, 37, 41, x, y))
for a in (35, -35):
    x, y = polar(43.75, a)
    plate = plate.union(cq.Workplane("XY").box(2.5, 3.0, 1.9, centered=(True, True, False)).rotate((0, 0, 0), (0, 0, 1), -a).translate((x, y, 34.9)))
part("plateau-moyeu-tete", plate, "#111214", "head", "PETG noir")
HYP.append("plateau : encoche avant pour le coin bas de l'ecran (z37,7) ; butees : 2 ergots tete az+-35 contre 2 taquets fixes az135/225 -> +-100 deg")
Rg, rp = 19.875, 6.625
part("couronne-z78", ann(12.0, Rg, 25.8, 29.2), "#111214", "head", "POM/PETG")
part("pignon-z26", cyl(rp, 25.8, 29.2, 26.5, 0).cut(cyl(1.5, 25, 30, 26.5, 0)), "#111214", "base", "POM")
HYP.append("engrenage m0,5 z26/z78 rapport 3,0, entraxe 26,5 par deport (x1+x2=+1,0) ; couronne SOUS le roulement z25,8-29,2 (cylindres primitifs)")
part("moteur-15BY-corps", cyl(7.5, 3.5, 14.5, 26.5, 0), "#B8BCC2", "base", "acier")
part("moteur-15BY-reducteur", box(20.5, 32.5, -5, 5, 14.5, 23.5), "#9EA2A8", "base", "acier/plastique")
part("moteur-15BY-arbre", cyl(1.5, 23.5, 33.5, 26.5, 0), "#D0D3D8", "base", "acier")
mb = ann(7.6, 9.5, 10.4, 14.0).translate((26.5, 0, 0)).union(box(34.0, 50.0, -3, 3, 10.4, 14.0).intersect(sph(Ri)))
part("support-moteur", mb, "#111214", "base", "PETG")
part("roulement-6806", ann(15.0, 21.0, 29.8, 36.8), "#C8CCD2", "base", "acier")
br = ann(21.0, 24.0, 29.8, 36.8)
for a in (135, 225, 315):
    arm = box(23.0, 57.0, -3, 3, 30.0, 33.5).rotate((0, 0, 0), (0, 0, 1), 90 - a)
    br = br.union(arm.intersect(sph(Ri)))
for a in (135, 225):
    x, y = polar(43.75, a)
    br = br.union(cq.Workplane("XY").box(3.5, 3.0, 2.0, centered=(True, True, False)).rotate((0, 0, 0), (0, 0, 1), -a).translate((x, y, 33.5)))
part("pont-roulement", br, "#111214", "base", "PETG")
part("carte-hall", box(-32, -24, -3, 3, 33.0, 33.8).union(box(-29.5, -26.5, -1.45, 1.45, 33.8, 35.1)), "#1C2A22", "base", "PCB + DRV5032")
part("aimant-3x1", cyl(1.5, 36.8, 37.8, -28.0, 0), "#9EA2A8", "head", "NdFeB")
led = ann(46.0, 52.0, 33.8, 34.6)
for k in range(8):
    x, y = polar(49.0, 22.5 + 45*k); led = led.union(box(x-2.5, x+2.5, y-2.5, y+2.5, 34.6, 36.2))
part("anneau-LED", led, "#1C2A22", "base", "PCB + 8 LED")
# boucle pivot : 2 cables JST-SH 6 fils
lp = []
for sgn in (-1, 1):
    p0 = w(hb_B - 2.2, -18.2 - 2.3 - 1.0, 8.5*sgn)
    pts = [p0, (-sgn*5.0, 8.0, 39.3), (-sgn*5.0, 2.0, 33.0), (-sgn*7.0, -4.0, 24.0), (-9.0, sgn*6.0, 17.0), (-18.0, sgn*9.0, 12.2)]
    lp.append(plen(pts)); part("cable-pivot-%s" % ("A" if sgn < 0 else "B"), rod(pts, 1.0), "#202022", "head", "JST-SH 6 fils")

# ---------------- base : carte, cellule, HP, USB
try:
    bs = cq.importers.importStep(os.path.join(ROOT, "kicad/exports/pcb_base/orbe_base.step")).val().translate(cq.Vector(0, 0, 8.7))
    part("carte-base-spark", cq.Workplane("XY").add(bs), "#1C2A22", "base", "PCB+composants (spark)"); SPARK["base"] = "STEP spark"
except Exception as e:
    SPARK["base"] = "placeholder (%s)" % e
    part("carte-base", cyl(38.5, 8.7, 9.9), "#1C2A22", "base", "PCB")
part("usb-c", box(-4.47, 4.47, -40.6, -33.3, 9.9, 13.16), "#C8CCD2", "base", "acier")
part("jst-ph-batterie", box(-25.0, -19.0, 19.0, 25.0, 9.9, 16.1), "#E8E4D8", "base", "JST-PH vertical")
part("jst-moteur-4P", box(11.0, 17.0, -14.3, -9.7, 9.9, 14.2), "#E8E4D8", "base", "JST-SH 4P")
part("jst-anneau-3P", box(17.0, 22.0, 12.2, 16.8, 9.9, 14.2), "#E8E4D8", "base", "JST-SH 3P")
jp = box(-23.3, -18.7, 4.7, 13.3, 9.9, 14.3).union(box(-23.3, -18.7, -13.3, -4.7, 9.9, 14.3))
part("jst-pivot-base-x2", jp, "#E8E4D8", "base", "JST-SH 6P")
part("tampon-2x220uF", box(-34.0, -26.0, 6.75, 17.25, 9.9, 11.9), "#3A3A3A", "base", "polymere")
part("cellule-604050", box(-22.0, 18.0, -25, 25, 2.5, 8.5), "#3A4C7A", "base", "LiPo 1600 mAh")
HP_D = 27.0; hp_zc = 22.6; hp_r = HP_D/2
face_y = min(math.sqrt(Ri**2 - (hp_r*C(t))**2 - (hp_zc + hp_r*S(t) - zc)**2) for t in [i*math.pi/90 for i in range(180)]) - 0.3
part("haut-parleur", cq.Workplane("XZ").center(0, hp_zc).circle(hp_r).extrude(5.5).translate((0, face_y, 0)), "#3B3B40", "base", "HP")
part("caisson-HP", box(-15, 15, face_y - 5.5 - 9.5, face_y - 5.5, hp_zc - hp_r, hp_zc + hp_r), "#111214", "base", "PETG")
HYP.append("HP O28 -> O27 (z %.1f-%.1f) : jeux %.2f sur la cellule et %.2f sous la fente ; caisson 9,5" % (hp_zc-hp_r, hp_zc+hp_r, hp_zc-hp_r-8.5, 36.8-(hp_zc+hp_r)))
ins = None; scr = None
for x, y in bb_holes:
    i_ = cq.Workplane("XY").center(x, y).circle(1.6).circle(1.0).extrude(4.0).translate((0, 0, 4.7)); ins = i_ if ins is None else ins.union(i_)
    s_ = cyl(1.9, 9.9, 11.2, x, y).union(cyl(1.0, 5.0, 9.9, x, y)); scr = s_ if scr is None else scr.union(s_)
for a in cols_az:
    x, y = polar(R_COL, a)
    ins = ins.union(cq.Workplane("XY").center(x, y).circle(1.6).circle(1.0).extrude(4.0).translate((0, 0, 40.0)))
    scr = scr.union(cyl(1.9, 36.7, 38.0, x, y)).union(cyl(1.0, 38.0, 43.5, x, y))
part("inserts-laiton-M2", ins, "#C9A24A", "base", "laiton")
part("vis-M2", scr, "#9EA2A8", "base", "acier")

CHECK_ONLY = {"jst-pivot-tete-x2", "tampon-2x220uF"} if SPARK.get("head") == "STEP spark" and SPARK.get("base") == "STEP spark" else set()
ALL = P; P = [p for p in ALL if p[0] not in CHECK_ONLY]
# ---------------- export assemblage + STL
COL = lambda h: cq.Color(int(h[1:3], 16)/255, int(h[3:5], 16)/255, int(h[5:7], 16)/255, 1.0)
SH = {nm: wp.findSolid() if hasattr(wp, "findSolid") else wp for nm, wp, *_ in ALL}
asm = cq.Assembly(name="grokball-v2")
for nm, wp, col, grp, mat in P: asm.add(SH[nm], name=nm, color=COL(col))
asm.save(os.path.join(HERE, "grokball-assembly-v2.step"), "STEP")
print("STEP ok", len(P))
for nm in [p[0] for p in P]: cq.exporters.export(SH[nm], os.path.join(STL, nm + ".stl"), tolerance=0.05, angularTolerance=0.2)
print("STL ok")
def glb(a, path):
    try: a.save(path, "GLTF"); return "cq"
    except Exception as e:
        import trimesh
        sc = trimesh.Scene()
        for nm, wp, col, grp, mat in P:
            m = trimesh.load(os.path.join(STL, nm + ".stl")); m.visual.face_colors = [int(col[i:i+2], 16) for i in (1, 3, 5)] + [255]
            sc.add_geometry(m, node_name=nm)
        sc.export(path); return "trimesh"
print("GLB", glb(asm, os.path.join(HERE, "grokball-assembly-v2.glb")))
# eclate
ex = cq.Assembly(name="grokball-v2-eclate")
for nm, wp, col, grp, mat in P:
    bb = SH[nm].BoundingBox(); c = bb.center
    v = cq.Vector(c.x*0.7, c.y*0.7, (c.z - 30.0)*1.1 + (30.0 if grp == "head" else 0.0))
    ex.add(SH[nm], name=nm, color=COL(col), loc=cq.Location(v))
ex.save(os.path.join(HERE, "grokball-exploded-v2.step"), "STEP")
try: ex.save(os.path.join(HERE, "grokball-exploded-v2.glb"), "GLTF")
except Exception as e: print("exploded glb fail", e)
print("eclate ok")

# ---------------- collisions (bbox puis volume)
names = list(SH); coll = []
VOL = {"cable", "jst"}  # cable enfiche dans son connecteur = volontaire
for i in range(len(names)):
    for j in range(i+1, len(names)):
        a, b = SH[names[i]], SH[names[j]]
        A, B = a.BoundingBox(), b.BoundingBox()
        if A.xmax < B.xmin or B.xmax < A.xmin or A.ymax < B.ymin or B.ymax < A.ymin or A.zmax < B.zmin or B.zmax < A.zmin: continue
        try: v = a.intersect(b).Volume()
        except Exception: v = -1
        if v > 0.01 or v < 0:
            if "spark" in names[i] + names[j] and (names[i] in CHECK_ONLY or names[j] in CHECK_ONLY): coll.append((names[i], names[j], round(v, 3), "volontaire")); continue
            vol = ("cable" in names[i] or "cable" in names[j]) and ("jst" in names[i] + names[j] or "spark" in names[i] + names[j] or "ffc" in names[i]+names[j])
            coll.append((names[i], names[j], round(v, 3), "volontaire" if vol else "A CORRIGER"))
# controles forma
zone = sph(Ro).intersect(box(-100, 100, -100, 0, 70, 200)).findSolid()
METAL = ["inserts-laiton-M2", "vis-M2", "aimant-3x1", "lest-acier", "moteur-15BY-corps", "moteur-15BY-reducteur", "moteur-15BY-arbre", "roulement-6806", "usb-c", "wroom-1U"]
dmin = {m: round(SH[m].distance(zone), 2) for m in METAL}
dtact = round(SH["bouton-tact"].distance(zone), 2); dtact_ant = round(SH["bouton-tact"].distance(SH["antenne-FPC-AIWF019"]), 1)
ideal = (sph(Ro).cut(sph(Ri))).intersect(box(-100, 100, -100, 0, 70, 200)).findSolid().Volume()
real = SH["coque-tete"].intersect(zone).Volume()
holes = 0.0
chk = dict(metal_to_zone_min=min(dmin.values()), metal_to_zone=dmin, tact_switch_to_zone=dtact, tact_switch_to_antenna=dtact_ant,
           shell_zone_vol_real_vs_ideal=[round(real, 1), round(ideal, 1)],
           hp_gap_cell=round(hp_zc-hp_r-8.5, 2), hp_gap_slot=round(36.8-(hp_zc+hp_r), 2),
           antenna_cable_geo=round(L_geo, 1), antenna_cable_need=round(L_need, 1), antenna_cable_std=std,
           pivot_cables=[round(x, 1) for x in lp], spark=SPARK, n_parts=len(P))
real_coll = [c for c in coll if c[3] != "volontaire"]
line = "collisions %d (+%d volontaires) : %s" % (len(real_coll), len(coll)-len(real_coll), "; ".join("%s/%s %.2f" % c[:3] for c in real_coll) or "aucune")
open(os.path.join(HERE, "interference-v2.txt"), "w").write(line + "\nvolontaires: " + "; ".join("%s/%s %.2f" % c[:3] for c in coll if c[3] == "volontaire") + "\n" + json.dumps(chk, ensure_ascii=False) + "\nHYP: " + " | ".join(HYP) + "\n")
print(line); print(json.dumps(chk, ensure_ascii=False))

# ---------------- coupe PNG (x=0 et y=0)
import trimesh, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, axs = plt.subplots(1, 2, figsize=(14, 7))
for ax, (nv, ij, ttl) in zip(axs, (((1, 0, 0), (1, 2), "coupe x=0 (Y avant ->, Z)"), ((0, 1, 0), (0, 2), "coupe y=0 (X az90 ->, Z)"))):
    for nm, wp, col, grp, mat in P:
        m = trimesh.load(os.path.join(STL, nm + ".stl"))
        s = m.section(plane_origin=(0, 0, 0.001), plane_normal=nv)
        if s is None: continue
        for d in s.discrete: ax.plot(d[:, ij[0]], d[:, ij[1]], color=col if col not in ("#ECE8DE",) else "#B8A98A", lw=0.8)
    ax.set_aspect("equal"); ax.set_title(ttl); ax.grid(alpha=0.2)
fig.suptitle("Grokball V2 - coupes G3 (brouillon)"); fig.savefig(os.path.join(HERE, "grokball-section-v2.png"), dpi=110)
print("PNG ok")
