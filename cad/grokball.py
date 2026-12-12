#!/usr/bin/env python3
"""Grokball V2 — CAO paramétrique, PHASE 1 (squelette, contours de cartes, contrôles).
BROUILLON G3 — HYP marquées. Unités mm. Repère monde : origine au plan de pose, Z haut,
axe du pivot = Z, az 0° = avant = +Y, az 90° = +X, sens horaire vu de dessus.
Usage : /workspace/cad-venv-g2/bin/python cad/grokball.py   (génère cad/board/* + cad/grokball-skeleton-v2.step + cad/board/g3-phase1-checks.json)
Rien de /workspace/sphere-70mm/.
"""
import json, math, os
import cadquery as cq
import ezdxf

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_B = os.path.join(HERE, "board")
os.makedirs(OUT_B, exist_ok=True)
S = math.sin; C = math.cos; rad = math.radians

# ------------------------------------------------------------------ paramètres (HYP = hypothèse)
P = dict(
    R_out=57.5, zc=46.0, wall=2.5, z_sep=36.8, slot=1.2, H=103.5,           # forma G1b V2
    glass_d=56.0, glass_t=2.5, glass_over=0.5, tilt=25.0,                  # verre Ø56 en calotte, +25°
    floor_t=2.5, lest_d=56.0,                                              # plancher lesté HYP
    # écran ND018AMC466466-B02 (parts) : module 48,15 x 47,10 x 2,57 ; actif 43,76 (HYP 44,5 forma)
    disp_w=47.10, disp_h=48.15, disp_t=2.57, disp_active=43.76, disp_off=-3.35, disp_front_depth=13.9,
    cam_s=23.4, cam_body=(8.0, 8.0, 5.0), cam_ap=4.0,
    # carte de tête
    hb_d=46.0, hb_t=1.2, conn_gap=2.2, hb_s=0.0,
    # moteur : variable unique, 15BY 1/150 vertical décalé (az 90°), HYP
    motor="15BY",
    # base
    cell=(40.0, 50.0, 6.0), cell_alt=(34.0, 50.0, 5.0),                    # 604050 enveloppe / 503450
    bb_z0=8.7, bb_t=1.2, bb_r=38.5,                                        # carte base
    bearing=(30.0, 42.0, 7.0), bearing_z0=29.8,                            # 6806-2RS
    hp=(28.0, 5.5), hp_z=22.6, hp_box=10.0,
    gear_Rg=22.5, gear_rp=4.0, gear_m=0.5,                                 # couronne/pignon HYP
    mic_ring_r=15.0, mic_z_top=98.2, mic_t=1.0,
)
MOTORS = {  # corps (Ø, h) + réducteur (l, w, h) + arbre (Ø, L) ; h totale
    "15BY": dict(d=15.0, h=11.0, red=(12.0, 10.0, 9.0), shaft=(3.0, 10.0)),
    "28BYJ": dict(d=28.0, h=19.0, red=(0, 0, 0), shaft=(5.0, 9.5)),
}
M = MOTORS[P["motor"]]
M_total = M["h"] + M["red"][2] + M["shaft"][1]

def r_in(z):   # rayon intérieur de la coque (paroi) à la cote z
    return math.sqrt(max(0.0, (P["R_out"] - P["wall"]) ** 2 - (z - P["zc"]) ** 2))
def r_out(z):
    return math.sqrt(max(0.0, P["R_out"] ** 2 - (z - P["zc"]) ** 2))

n = (0.0, C(rad(P["tilt"])), S(rad(P["tilt"])))      # normale de la face
u = (0.0, -S(rad(P["tilt"])), C(rad(P["tilt"])))     # "haut" le long de la face
R_gi = P["R_out"] - P["wall"] + 0.0                   # verre : intérieur à R_out+0,5-2,5 = 55,5
R_gin = P["R_out"] + P["glass_over"] - P["glass_t"]
def sag(rho):  # flèche de la face intérieure du verre à ρ de l'axe de la face
    return R_gin - math.sqrt(R_gin ** 2 - rho ** 2)

def w(d, s, x=0.0):  # point monde depuis (x local droite-de-face = -X monde, s le long de la face, d le long de n)
    return (-x, d * n[1] + s * u[1], P["zc"] + d * n[2] + s * u[2])

# ------------------------------------------------------------------ contrôles chiffrés
chk = {}
# 1. coque
chk["foot_d"] = 2 * r_out(0); chk["foot_inner_d"] = 2 * r_in(0); chk["sep_outer_d"] = 2 * r_out(P["z_sep"])
chk["inner_d_vs_z"] = {str(z): round(2 * r_in(z), 1) for z in (0, 2.5, 3.5, 6, 8.7, 10, 16.6, 20, 30, 36.8)}
# 2. empilement tête (distances depuis le centre de la sphère le long de n)
P["disp_center_depth"] = P["disp_front_depth"] + P["disp_t"] / 2
disp_ctr_d = R_gin - P["disp_center_depth"]
disp_front_d = disp_ctr_d + P["disp_t"] / 2; disp_back_d = disp_ctr_d - P["disp_t"] / 2
corner_rho = math.hypot(P["disp_w"] / 2, P["disp_h"] / 2 - P["disp_off"] * -1 * 0 + abs(P["disp_off"]))
corner_rho = max(math.hypot(P["disp_w"] / 2, abs(P["disp_off"]) + P["disp_h"] / 2), math.hypot(P["disp_w"] / 2, abs(P["disp_off"]) - P["disp_h"] / 2))
need_depth = sag(corner_rho)
chk["display"] = dict(corner_rho=round(corner_rho, 2), sag_corner=round(need_depth, 2), centre_depth_used=P["disp_center_depth"],
    marge_coin_verre=round(P["disp_front_depth"] - need_depth, 2), front_depth=P["disp_front_depth"],
    front_d=round(disp_front_d, 2), back_d=round(disp_back_d, 2),
    bottom_to_glass_rim=round(P["glass_d"] / 2 - (abs(P["disp_off"]) + P["disp_h"] / 2), 2),
    active_to_cam_aperture=round((P["cam_s"] - P["cam_ap"] / 2) - (P["disp_off"] + P["disp_active"] / 2), 2))
hb_F = disp_back_d - P["conn_gap"]; hb_B = hb_F - P["hb_t"]
Rb = P["hb_d"] / 2
low_back = P["zc"] + hb_B * n[2] - Rb * u[2] * -1 * -1  # (placeholder, recalculé ci-dessous)
z_low_B = P["zc"] + hb_B * n[2] + (P["hb_s"] - Rb) * u[2]
z_low_F = P["zc"] + hb_F * n[2] + (P["hb_s"] - Rb) * u[2]
chk["head_board"] = dict(d_F=round(hb_F, 2), d_B=round(hb_B, 2), rim_radius_front=round(math.hypot(hb_F, Rb), 2), shell_inner=P["R_out"] - P["wall"],
    margin_rim=round(P["R_out"] - P["wall"] - math.hypot(hb_F, Rb), 2), z_lowest_back=round(z_low_B, 2), margin_above_plate=round(z_low_B - (P["z_sep"] + P["slot"]), 2),
    centre_world_F=[round(v, 2) for v in w(hb_F, P["hb_s"])], origin_B_world=[round(v, 2) for v in w(hb_B, P["hb_s"])], display_centre_local_y=P["disp_off"] - P["hb_s"], camera_local_y=P["cam_s"] - P["hb_s"])
# antenne : WROOM-1 débordant ?
cam_s = P["cam_s"]
disp_top_s = P["disp_off"] + P["disp_h"] / 2
board_top_s = P["hb_s"] + Rb
shell_s_max = math.sqrt((P["R_out"] - P["wall"]) ** 2 - hb_B ** 2)
overhang_possible = shell_s_max - 3.0 - board_top_s
ant_start = board_top_s + 6.5  # début de la zone antenne si le module affleure le bord
chk["antenna"] = dict(board_top_s=round(board_top_s, 2), display_top_s=round(disp_top_s, 2), shell_s_max=round(shell_s_max, 2),
    overhang_max_mm=round(overhang_possible, 2), antenna_to_display_edge_inplane=round(max(0.0, (board_top_s + 6.3) - disp_top_s), 2),
    depth_gap_antenna_to_display_metal=round(P["conn_gap"] + P["hb_t"], 2), required_keepout=15.0,
    inplane_best_with_tab=round((shell_s_max - 3.0) - 6.3 - disp_top_s, 2), verdict="WROOM-1 (antenne PCB) NON : le module écran métallique 47,10 x 48,15 recouvre toute la carte Ø46 a 3,4 de profondeur ; meme avec une languette de carte de 18 mm l antenne reste a ~10,8 en plan du bord du module (5,2 sans languette) contre 15 requis. Recommande : WROOM-1U + antenne FPC collee sur la coque (haut/arriere)")
ant_pt = (0.0, -(P["R_out"] - P["wall"]) * C(rad(40)), P["zc"] + (P["R_out"] - P["wall"]) * S(rad(40)))
dm = w(disp_back_d, P["disp_off"])
chk["antenna"]["fpc_antenna_point_az180_el40"] = [round(v, 1) for v in ant_pt]
chk["antenna"]["dist_to_display_mm"] = round(math.dist(ant_pt, dm), 1)
mic_pts = [(P["mic_ring_r"] * S(rad(a)), P["mic_ring_r"] * C(rad(a)), P["mic_z_top"]) for a in (45, 135, 225, 315)]
chk["antenna"]["dist_to_nearest_mic_mm"] = round(min(math.dist(ant_pt, m) for m in mic_pts), 1)
# caméra
cam_lens_d = R_gin - sag(P["cam_s"])
chk["camera"] = dict(lens_d=round(cam_lens_d, 2), body_back_d=round(cam_lens_d - P["cam_body"][2], 2), gap_to_display_front=round((cam_lens_d - P["cam_body"][2]) - disp_front_d, 2),
    body_low_edge_s=round(P["cam_s"] - P["cam_body"][1] / 2, 2), overlap_in_plan_with_display_top=round(disp_top_s - (P["cam_s"] - P["cam_body"][1] / 2), 2))
# base : cellule, moteur, bearing, loop
cell = P["cell"]; cz0 = P["floor_t"]
mot_a = P["gear_Rg"] + P["gear_rp"]
res = {}
for nm, c in (("604050_6x40x50", P["cell"]), ("503450_5x34x50", P["cell_alt"])):
    xmax = mot_a - M["d"] / 2 - 1.0
    xmin = xmax - c[0]; hy = c[1] / 2
    corners = [(xmin, hy), (xmin, -hy), (xmax, hy), (xmax, -hy)]
    rc = max(math.hypot(*q) for q in corners)
    res[nm] = dict(x_range=[round(xmin, 1), round(xmax, 1)], y=[-hy, hy], corner_r=round(rc, 2), r_in_at_floor=round(r_in(cz0), 2), margin=round(r_in(cz0) - rc, 2),
                   z=[cz0, cz0 + c[2]])
chk["cell"] = res
# "à côté du moteur" sur l'axe : impossible
best = None
for zb in (2.5, 3.5, 5, 8, 12, 20, 30):
    need = (P["cell"][0] + 8.5)  # arête proche à 8,5 de l'axe
    rc = math.hypot(need + 0.0, P["cell"][1] / 2)
    chk.setdefault("cell_beside_axis_motor", {})[str(zb)] = dict(corner_r=round(rc, 1), r_in=round(r_in(zb), 1), fits=rc <= r_in(zb) - 0.5)
mt_z0 = 3.5
chk["motor"] = dict(model=P["motor"], total_h=M_total, z=[mt_z0, mt_z0 + M_total], centre_x=mot_a, edge_r=mot_a + M["d"] / 2,
    r_in_at_z0=round(r_in(mt_z0), 2), margin_wall=round(r_in(mt_z0) - (mot_a + M["d"] / 2), 2),
    body_top_z=mt_z0 + M["h"] + M["red"][2], bearing_bottom_z=P["bearing_z0"], pinion_z=[mt_z0 + M_total - 3.2, mt_z0 + M_total + 1.5],
    gear_ratio=round(P["gear_Rg"] / P["gear_rp"], 2), head_speed_deg_s_at_600pps=round(0.12 / (P["gear_Rg"] / P["gear_rp"]) * 600, 1),
    bearing_outer_to_motor_edge=round((mot_a - M["d"] / 2) - 21.0, 2))
loop = {}
for r_, nt in ((12.0, 1.0), (12.0, 1.25), (10.0, 1.0)):
    hh = P["bearing_z0"] + P["bearing"][2] - (P["bb_z0"] + P["bb_t"])
    L = math.hypot(2 * math.pi * r_ * nt, hh) + 24
    loop["r%.0f_t%.2f" % (r_, nt)] = round(L, 0)
chk["pivot_loop"] = dict(free_height=round(hh, 1), lengths_mm=loop, verdict=">=80 : JST-SH 2x6 fils (proto) OK ; FPC spirale non nécessaire")
chk["bearing_hole_for_cables_d"] = P["bearing"][0]
# HP / USB / base board
hp_y_face = min(math.sqrt((P["R_out"] - P["wall"]) ** 2 - (14 * C(t)) ** 2 - (P["hp_z"] + 14 * S(t) - P["zc"]) ** 2) for t in [i * math.pi / 36 for i in range(72)]) - 0.3
chk["hp"] = dict(z=[P["hp_z"] - 14, P["hp_z"] + 14], face_y=round(hp_y_face, 2), body_y=[round(hp_y_face - P["hp"][1], 2), round(hp_y_face, 2)],
                 box_back_y=round(hp_y_face - P["hp"][1] - P["hp_box"], 2), gap_to_cell_y=round(hp_y_face - P["hp"][1] - P["hp_box"] - cell[1] / 2, 2), vertical_gap_to_cell=round(P["hp_z"] - 14 - (cz0 + cell[2]), 2), box_back_to_bearing_R21=round(hp_y_face - P["hp"][1] - P["hp_box"] - 21.0, 2))
usb_z = P["bb_z0"] + P["bb_t"] + 3.26 / 2
chk["usb"] = dict(centre_z=round(usb_z, 2), wall_inner_y=round(-r_in(usb_z), 2), outer_y=round(-r_out(usb_z), 2))
chk["stack_z"] = dict(plate=[0, P["floor_t"]], cell=[cz0, cz0 + cell[2]], base_board=[P["bb_z0"], P["bb_z0"] + P["bb_t"]], motor=[mt_z0, mt_z0 + M_total],
                      bearing=[P["bearing_z0"], P["bearing_z0"] + P["bearing"][2]], sep_top=P["z_sep"])
chk["base_verdict"] = "OUI" if (min(v["margin"] for v in res.values()) > 0 and chk["motor"]["margin_wall"] > 0 and chk["hp"]["vertical_gap_to_cell"] >= 0 and chk["hp"]["box_back_to_bearing_R21"] > 0) else "NON"
chk["min_margin_mm"] = round(min(res["604050_6x40x50"]["margin"], chk["motor"]["margin_wall"], chk["hp"]["vertical_gap_to_cell"] if chk["hp"]["vertical_gap_to_cell"] > 0 else 9, chk["hp"]["box_back_to_bearing_R21"], chk["head_board"]["margin_above_plate"]), 2)
# micros
mic = dict(top_z=P["mic_z_top"], r=14.3, shell_inner_z=round(P["zc"] + r_in.__call__(0) * 0 + math.sqrt((P["R_out"] - P["wall"]) ** 2 - 14.3 ** 2), 2))
mic["gasket_compressed"] = round(mic["shell_inner_z"] - P["mic_z_top"], 2)
mic["board_rmax_touch"] = round(math.sqrt((P["R_out"] - P["wall"]) ** 2 - (P["mic_z_top"] - P["zc"]) ** 2), 2)
mic["hole_tilt_deg"] = round(math.degrees(math.asin(P["mic_ring_r"] / P["R_out"])), 1)
chk["mics"] = mic

# ------------------------------------------------------------------ DXF / STEP des cartes
def new_dxf():
    d = ezdxf.new("R2010"); d.units = 4
    for name, col in (("BOARD_OUTLINE", 7), ("HOLES", 3), ("KEEPOUT_ALL", 1), ("ZONE_F", 5), ("ZONE_B", 4), ("TEXT", 8), ("AXES", 9)):
        d.layers.add(name, color=col)
    return d

def box_pts(cx, cy, w_, h_, rot=0.0):
    c, s = C(rad(rot)), S(rad(rot))
    pts = [(-w_ / 2, -h_ / 2), (w_ / 2, -h_ / 2), (w_ / 2, h_ / 2), (-w_ / 2, h_ / 2)]
    return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in pts]

ZONES = {}
def add_zone(dxf, board, face, name, cx, cy, w_, h_, zmax, rot=0.0, note="", ko=False):
    layer = "KEEPOUT_ALL" if ko else ("ZONE_F" if face == "F" else "ZONE_B")
    msp = dxf.modelspace()
    msp.add_lwpolyline(box_pts(cx, cy, w_, h_, rot), close=True, dxfattribs={"layer": layer})
    msp.add_text("%s %s Zmax %.1f" % (face, name, zmax), dxfattribs={"layer": "TEXT", "height": 0.9, "insert": (cx - w_ / 2, cy)})
    ZONES.setdefault(board, []).append(dict(face=face, name=name, cx=cx, cy=cy, w=w_, h=h_, rot=rot, zmax=zmax, note=note, keepout=ko))

def circ(dxf, layer, x, y, r_):
    dxf.modelspace().add_circle((x, y), r_, dxfattribs={"layer": layer})

def zone_solids(board, zlist, z_face_top, z_face_bot, thick):
    out = []
    for z_ in zlist:
        if z_["keepout"] and z_["zmax"] <= 0: continue
        h = z_["zmax"]
        if z_["face"] == "F": zb = z_face_top
        else: zb = z_face_bot - h
        s = cq.Workplane("XY").workplane(offset=zb).transformed(rotate=(0, 0, z_["rot"])).center(0, 0)
        # boîte centrée
        bx = cq.Workplane("XY").box(z_["w"], z_["h"], h, centered=(True, True, False)).rotate((0, 0, 0), (0, 0, 1), z_["rot"]).translate((z_["cx"], z_["cy"], zb))
        out.append((z_["face"] + "_" + z_["name"], bx))
    return out

def save_board(name, outline_wp, dxf, thick, zlist, z_top_ref, extra=None):
    dxf.saveas(os.path.join(OUT_B, "grokball-%s-outline-keepout.dxf" % name))
    slab = outline_wp.extrude(thick)
    asm = cq.Assembly(name="grokball-%s-envelope" % name)
    asm.add(slab, name="PCB_%s" % name, color=cq.Color(0.1, 0.5, 0.2, 0.9))
    for nm, s in zone_solids(name, zlist, thick, 0.0, thick):
        asm.add(s, name="ZMAX_" + nm, color=cq.Color(0.9, 0.3, 0.2, 0.35))
    if extra:
        for nm, s in extra: asm.add(s, name=nm, color=cq.Color(0.8, 0.8, 0.2, 0.4))
    asm.save(os.path.join(OUT_B, "grokball-%s-envelope.step" % name), "STEP")

# ---- carte de tête (repère carte : X = droite vue de face, Y = vers la caméra/haut de la face, Z = n vers l'utilisateur ; origine = centre carte ; face F = +Z)
dx = new_dxf(); msp = dx.modelspace(); Rb = P["hb_d"] / 2
circ(dx, "BOARD_OUTLINE", 0, 0, Rb)
hole_pts = [(19.5 * C(rad(a)), 19.5 * S(rad(a))) for a in (45, 135, 225, 315)]
for hx, hy in hole_pts:
    circ(dx, "HOLES", hx, hy, 1.1); circ(dx, "KEEPOUT_ALL", hx, hy, 2.75)
cam_y = P["cam_s"] - P["hb_s"]
add_zone(dx, "head", "F", "FPC_ECRAN_24P_OK-14GM024-04", 0, -16.8, 16.0, 4.6, 2.0, note="embase FPC 24P 0,5, H2,0 ; nappe module repliée dessous")
add_zone(dx, "head", "F", "FPC_CAMERA_24P", 0, 16.4, 16.0, 4.6, 2.0, note="HC-FPC-0.5-24P-FHH20 H2,0 ; nappe caméra vient du dessus (bord haut)")
add_zone(dx, "head", "F", "SOUS_ECRAN_GENERAL", 0, -3.0, 44.0, 47.0, 2.0, note="entre dos du module et face F : jeu %.1f" % P["conn_gap"])
add_zone(dx, "head", "B", "JST_PIVOT_A_SM06B", -8.5, -18.2, 8.6, 4.6, 4.4, rot=0, note="JST-SH 6P, ouverture vers -Y (bas)")
add_zone(dx, "head", "B", "JST_PIVOT_B_SM06B", 8.5, -18.2, 8.6, 4.6, 4.4, rot=0, note="JST-SH 6P, ouverture vers -Y (bas)")
add_zone(dx, "head", "B", "FFC_MICS_6P", 0, 18.0, 8.0, 3.6, 2.0, note="FFC 6P 0,5 H2,0 vers anneau micros (au pôle)")
add_zone(dx, "head", "B", "WROOM-1U_19x18", -1.0, 1.5, 19.2, 18.0, 3.3, note="module 19,2x18 ; IPEX côté +Y (haut) ; cuivre/GND libre sous IPEX selon Espressif")
add_zone(dx, "head", "B", "GENERAL", 0, 0, 40.0, 40.0, 5.0, note="Zmax B général ; 4,4 près du bord bas (reste >=0,9 sous le plateau z 38)")
add_zone(dx, "head", "B", "KO_CABLE_IPEX_ANTENNE", 0, 12.5, 12.0, 7.0, 0.0, ko=True, note="passage câble IPEX vers antenne FPC coque")
msp.add_text("TETE Ø%.0f x %.1f  F=+Z vers utilisateur  X droite vue de face  Y vers camera" % (P["hb_d"], P["hb_t"]), dxfattribs={"layer": "TEXT", "height": 1.2, "insert": (-22, -26)})
extra = [("KO_CAMERA_8x8x5_hors_carte", cq.Workplane("XY").box(8, 8, 5, centered=(True, True, False)).translate((0, cam_y, 0.0)))]
save_board("head-board", cq.Workplane("XY").circle(Rb).extrude(1).faces(">Z").workplane().pushPoints(hole_pts).hole(2.2) if False else cq.Workplane("XY").circle(Rb).pushPoints(hole_pts).circle(1.1), dx, P["hb_t"], ZONES["head"], 0, None)

# ---- carte de base (vue de dessus : X = +X monde (az 90°), Y = +Y (avant) ; F = dessus)
db = new_dxf(); R_ = P["bb_r"]
def base_outline():
    sk = cq.Workplane("XY").circle(R_).extrude(1)
    sk = sk.cut(cq.Workplane("XY").box(34, 20, 4, centered=(True, False, True)).translate((0, 22.0, 0)))          # encoche HP
    sk = sk.cut(cq.Workplane("XY").center(mot_a, 0).circle(8.75).extrude(2, both=True))                            # moteur
    sk = sk.cut(cq.Workplane("XY").box(30, 4, 4, centered=(False, True, True)).translate((mot_a, 0, 0)))            # fente jusqu'au bord
    sk = sk.union(cq.Workplane("XY").box(14, 6, 1, centered=(True, False, False)).translate((0, -39.8, 0)))        # languette USB-C
    return sk
# DXF : polyligne approchée par shapely
from shapely.geometry import Point, box as sbox
from shapely import affinity
poly = Point(0, 0).buffer(R_, 128)
poly = poly.difference(sbox(-17, 22, 17, 45)).difference(Point(mot_a, 0).buffer(8.75, 64).union(sbox(mot_a, -2, 50, 2)))
poly = poly.union(sbox(-7, -39.8, 7, -34))
msp = db.modelspace()
def dxf_poly(msp, geom, layer):
    for g in (geom.geoms if hasattr(geom, "geoms") else [geom]):
        msp.add_lwpolyline(list(g.exterior.coords), close=True, dxfattribs={"layer": layer})
dxf_poly(msp, poly, "BOARD_OUTLINE")
bh = [(35.5 * S(rad(a)), 35.5 * C(rad(a))) for a in (55, 125, 235, 305)]
for hx, hy in bh:
    circ(db, "HOLES", hx, hy, 1.1); circ(db, "KEEPOUT_ALL", hx, hy, 2.75)
circ(db, "KEEPOUT_ALL", 0, 0, 17.0)   # boucle de câbles du pivot : aucune pièce r<17 (F), hauteur libre jusqu'au roulement
msp.add_text("KO boucle pivot r17", dxfattribs={"layer": "TEXT", "height": 0.9, "insert": (-8, 0)})
circ(db, "KEEPOUT_ALL", mot_a, 0, 10.5)  # moteur + dégagement
add_zone(db, "base", "F", "GENERAL", 0, 0, 70, 60, 4.0, note="Zmax F général 4,0 (spark proposait 3,0) ; plafond réel libre >> 20")
add_zone(db, "base", "F", "USB-C_milieu", 0, -36.6, 9.5, 8.0, 3.3, note="TYPE-C-31-M-12 ; centre z monde %.2f ; face avant à y=-40,6 ; ouverture coque 9,6x3,4 + lamage plug" % usb_z)
add_zone(db, "base", "F", "TAMPON_VSYS_2x220uF", -30.0, 12.0, 8.0, 10.5, 2.0, note="2 x 7,3x4,3x2,0 côte à côte")
add_zone(db, "base", "F", "JST_PIVOT_A", -21.0, -9.0, 4.6, 8.6, 4.4, rot=0, note="JST-SH 6P ouverture +X (vers l'axe)")
add_zone(db, "base", "F", "JST_PIVOT_B", -21.0, 9.0, 4.6, 8.6, 4.4, rot=0, note="JST-SH 6P ouverture +X (vers l'axe)")
add_zone(db, "base", "F", "JST_HALL_3P", -31.0, -12.0, 4.6, 5.0, 4.3, note="câble vers petite carte Hall (az 270°, r 26)")
add_zone(db, "base", "F", "JST_PH_BATTERIE", -22.0, 22.0, 7.0, 6.0, 6.2, note="B2B-PH-K ; câble cellule vers le bas par l'arête")
add_zone(db, "base", "F", "JST_MOTEUR_4P", 14.0, -12.0, 6.0, 4.6, 4.3, note="fils 15BY vers -X de la fente moteur")
add_zone(db, "base", "F", "JST_ANNEAU_3P", 26.0, 18.0, 5.0, 4.6, 4.3, note="VSYS/GND/DATA vers anneau LED")
add_zone(db, "base", "F", "ZONE_TMC2209_BOOST", 14.0, -26.0, 20.0, 12.0, 4.7, note="inductance 6x6 (SWPA6045) : 4,7 ; reste 4,0")
add_zone(db, "base", "B", "SOUS_CARTE", 0, 0, 70, 60, 0.0, ko=True, note="face B : aucune pièce (cellule à 0,2 sous la carte) ; vias/pastilles seulement")
msp.add_text("BASE Ø77 x %.1f  F=dessus  X=az90  Y=avant  z carte %.1f-%.1f" % (P["bb_t"], P["bb_z0"], P["bb_z0"] + P["bb_t"]), dxfattribs={"layer": "TEXT", "height": 1.2, "insert": (-34, -45)})
extra_b = [("KO_BOUCLE_PIVOT_r17", cq.Workplane("XY").circle(17).extrude(20).translate((0, 0, P["bb_t"]))),
           ("MOTEUR_15BY_vertical", cq.Workplane("XY").center(mot_a, 0).circle(7.5).extrude(M["h"] + M["red"][2] + M["shaft"][1]).translate((0, 0, -(P["bb_z0"] - mt_z0))))]
save_board("base-board", cq.Workplane("XY").add(base_outline().faces("<Z").wires().vals()) if False else cq.Workplane("XY").add(poly_wire := None) if False else None, db, P["bb_t"], ZONES["base"], 0, None, None) if False else None
db.saveas(os.path.join(OUT_B, "grokball-base-board-outline-keepout.dxf"))
base_slab = base_outline().faces("<Z").workplane().tag("x") if False else base_outline().translate((0, 0, 0)).intersect(cq.Workplane("XY").box(200, 200, 1.0, centered=(True, True, False))).translate((0, 0, 0))
base_slab = base_outline().cut(cq.Workplane("XY").box(300, 300, 5, centered=(True, True, False)).translate((0, 0, P["bb_t"])))
asm = cq.Assembly(name="grokball-base-board-envelope")
asm.add(base_slab, name="PCB_base-board", color=cq.Color(0.1, 0.5, 0.2, 0.9))
for nm, s in zone_solids("base", ZONES["base"], P["bb_t"], 0.0, P["bb_t"]): asm.add(s, name="ZMAX_" + nm, color=cq.Color(0.9, 0.3, 0.2, 0.35))
for nm, s in extra_b: asm.add(s, name=nm, color=cq.Color(0.8, 0.8, 0.2, 0.4))
asm.save(os.path.join(OUT_B, "grokball-base-board-envelope.step"), "STEP")

# ---- carte micros + bouton (pôle) Ø33 ; F = dessus (vers la coque)
dm_ = new_dxf(); circ(dm_, "BOARD_OUTLINE", 0, 0, 16.5)
mport = [(14.3 * S(rad(a)), 14.3 * C(rad(a))) for a in (45, 135, 225, 315)]
for px, py in mport:
    circ(dm_, "HOLES", px, py, 0.4); circ(dm_, "KEEPOUT_ALL", px, py, 1.5)
mh = [(11.0 * S(rad(a)), 11.0 * C(rad(a))) for a in (90, 180, 270)]
for hx, hy in mh: circ(dm_, "HOLES", hx, hy, 0.8); circ(dm_, "KEEPOUT_ALL", hx, hy, 2.0)
add_zone(dm_, "mics", "F", "BOUTON_TACT_5x5", 0, 0, 8.0, 8.0, 2.6, note="TS-1187A 5,1x5,1 ; plafond coque z %.2f au centre ; bouton Ø11 affleurant z 103,5" % (P["zc"] + (P["R_out"] - P["wall"])))
add_zone(dm_, "mics", "F", "JOINT_MICRO_x4", 0, 0, 0.1, 0.1, 0.9, note="joint Ø3,0/Ø1,2 comprimé 0,9 autour de chaque trou Ø0,8 (cercles)")
add_zone(dm_, "mics", "B", "MEMS_x4_bottom_port", 0, 14.3, 3.5, 2.65, 1.0, note="MSM261DDB019 3,50x2,65x0,98, port au dos : trou Ø0,8 dans la carte ; x4 à az 45/135/225/315 (grand côté tangentiel)")
add_zone(dm_, "mics", "B", "FFC_6P", 0, 9.0, 8.0, 3.6, 2.0, note="FFC 6P 0,5 H2,0, sortie vers -Y puis flex vers carte de tête")
dm_.modelspace().add_text("MICS Ø33 x 1.0  F=dessus(coque) X=az90 Y=avant  z top %.1f" % P["mic_z_top"], dxfattribs={"layer": "TEXT", "height": 1.0, "insert": (-15, -19)})
dm_.saveas(os.path.join(OUT_B, "grokball-mics-board-outline-keepout.dxf"))
mslab = cq.Workplane("XY").circle(16.5).extrude(P["mic_t"])
asm = cq.Assembly(name="grokball-mics-board-envelope"); asm.add(mslab, name="PCB_mics-board", color=cq.Color(0.1, 0.5, 0.2, 0.9))
for nm, s in zone_solids("mics", ZONES["mics"], P["mic_t"], 0.0, P["mic_t"]):
    if "JOINT" in nm: continue
    asm.add(s, name="ZMAX_" + nm, color=cq.Color(0.9, 0.3, 0.2, 0.35))
asm.save(os.path.join(OUT_B, "grokball-mics-board-envelope.step"), "STEP")

# ---- petite carte Hall 8 x 6 x 0,8 (az 270°, r 26, z 33,0-33,8) + anneau LED (annulaire Ø104/92)
dh = new_dxf(); dh.modelspace().add_lwpolyline(box_pts(0, 0, 8, 6), close=True, dxfattribs={"layer": "BOARD_OUTLINE"})
circ(dh, "HOLES", -2.5, 0, 0.8); add_zone(dh, "hall", "F", "DRV5032_SOT23", 1.5, 0, 3.2, 2.0, 1.3, note="capteur face dessus ; aimant Ø3x1 dans le plateau de tête à r 28, jeu 1,5-2")
dh.saveas(os.path.join(OUT_B, "grokball-hall-board-outline.dxf"))
ring_o, ring_i = 52.0, 46.0
dr = new_dxf(); circ(dr, "BOARD_OUTLINE", 0, 0, ring_o); circ(dr, "BOARD_OUTLINE", 0, 0, ring_i)
for a in (135, 225, 315):  # encoches des bras du roulement
    cx_, cy_ = 49 * S(rad(a)), 49 * C(rad(a))
    dr.modelspace().add_lwpolyline(box_pts(cx_, cy_, 12, 9, 90 - (90 - a) if False else -a), close=True, dxfattribs={"layer": "KEEPOUT_ALL"})
for k in range(8):
    a = 22.5 + 45 * k; circ(dr, "HOLES", 49 * S(rad(a)), 49 * C(rad(a)), 0.8)
dr.modelspace().add_text("ANNEAU LED 8x WS2812B (HYP) Ø104/92 z 33.8 ; 3 encoches bras roulement az135/225/315", dxfattribs={"layer": "TEXT", "height": 1.2, "insert": (-30, 0)})
dr.saveas(os.path.join(OUT_B, "grokball-led-ring-outline.dxf"))

# ------------------------------------------------------------------ squelette 3D (monde)
def sph(r): return cq.Workplane("XY").sphere(r).translate((0, 0, P["zc"]))
Ro, Ri = P["R_out"], P["R_out"] - P["wall"]
zb = lambda z0, z1: cq.Workplane("XY").box(300, 300, z1 - z0, centered=(True, True, False)).translate((0, 0, z0))
shell_ = sph(Ro).cut(sph(Ri))
base_shell = shell_.intersect(zb(0, P["z_sep"]))
fillet = shell_.intersect(zb(P["z_sep"], P["z_sep"] + P["slot"]))
head_shell = shell_.intersect(zb(P["z_sep"] + P["slot"], 200))
def along_n(wp_len, rad_, d0=0.0):
    pl = cq.Plane(origin=(0, 0, P["zc"]), xDir=(-1, 0, 0), normal=n)
    return cq.Workplane(pl).workplane(offset=d0).circle(rad_).extrude(wp_len)
window = along_n(70, P["glass_d"] / 2)
head_shell = head_shell.cut(window).cut(cq.Workplane("XY").circle(5.5).extrude(10).translate((0, 0, 98)))
glass = sph(Ro + P["glass_over"]).cut(sph(R_gin)).intersect(along_n(70, P["glass_d"] / 2))
pieces = [("base-shell_graphite", base_shell, (0.18, 0.19, 0.21)), ("filet-lumineux", fillet, (0.1, 0.1, 0.12)), ("head-shell_ivory", head_shell, (0.93, 0.91, 0.87)), ("glass-face_smoke", glass, (0.08, 0.08, 0.09))]
pieces.append(("lest-plate", cq.Workplane("XY").circle(P["lest_d"] / 2).extrude(P["floor_t"]), (0.4, 0.4, 0.42)))
c = P["cell"]; xm = mot_a - M["d"] / 2 - 1.0
pieces.append(("cell-604050-env", cq.Workplane("XY").box(c[0], c[1], c[2], centered=(False, True, False)).translate((xm - c[0], 0, cz0)), (0.2, 0.3, 0.8)))
pieces.append(("base-board", base_slab.translate((0, 0, P["bb_z0"])), (0.1, 0.5, 0.2)))
mt = cq.Workplane("XY").center(mot_a, 0)
pieces.append(("motor-15BY-body", mt.circle(M["d"] / 2).extrude(M["h"]).translate((0, 0, mt_z0)), (0.7, 0.7, 0.72)))
pieces.append(("motor-15BY-gearbox", cq.Workplane("XY").box(M["red"][0], M["red"][1], M["red"][2], centered=(True, True, False)).translate((mot_a, 0, mt_z0 + M["h"])), (0.6, 0.6, 0.65)))
pieces.append(("motor-15BY-shaft", mt.circle(M["shaft"][0] / 2).extrude(M["shaft"][1]).translate((0, 0, mt_z0 + M["h"] + M["red"][2])), (0.8, 0.8, 0.82)))
zp = mt_z0 + M_total - 3.2
pieces.append(("pinion-z16", mt.circle(P["gear_rp"] - 0.1).extrude(4.7).translate((0, 0, zp)), (0.9, 0.7, 0.2)))
brg = cq.Workplane("XY").circle(21).circle(15).extrude(P["bearing"][2]).translate((0, 0, P["bearing_z0"]))
pieces.append(("bearing-6806-2RS", brg, (0.75, 0.78, 0.8)))
pieces.append(("ring-gear_z90", cq.Workplane("XY").circle(P["gear_Rg"] - 0.25).circle(21.2).extrude(3.2).translate((0, 0, 32.0)), (0.1, 0.1, 0.12)))
pieces.append(("head-hub-plate", cq.Workplane("XY").circle(46).circle(15.5).extrude(1.2).translate((0, 0, 36.8)).cut(cq.Workplane("XY").center(-28, 0).circle(1.5).extrude(1.0).translate((0, 0, 36.8))), (0.1, 0.1, 0.12)))
hx_ = -1 if False else 0
hp_y = chk["hp"]["face_y"]
pieces.append(("speaker-28mm", cq.Workplane("XZ").center(0, P["hp_z"]).circle(14).extrude(P["hp"][1]).translate((0, hp_y, 0)), (0.25, 0.25, 0.28)))
pieces.append(("speaker-box", cq.Workplane("XY").box(30, P["hp_box"], 28, centered=(True, False, True)).translate((0, hp_y - P["hp"][1] - P["hp_box"], P["hp_z"])), (0.3, 0.3, 0.33)))
pieces.append(("usbc", cq.Workplane("XY").box(8.94, 7.3, 3.26, centered=(True, False, False)).translate((0, -40.6, P["bb_z0"] + P["bb_t"])), (0.7, 0.7, 0.7)))
pieces.append(("hall-board", cq.Workplane("XY").box(8, 6, 0.8, centered=(True, True, False)).translate((-28, 0, 33.0)), (0.1, 0.5, 0.2)))
pieces.append(("magnet-3x1", cq.Workplane("XY").circle(1.5).extrude(1.0).translate((-28, 0, 36.8)), (0.5, 0.5, 0.55)))
# tête
pl_h = cq.Plane(origin=w(hb_B, P["hb_s"]), xDir=(-1, 0, 0), normal=n)
hbs = cq.Workplane(pl_h).circle(Rb).extrude(P["hb_t"])
pieces.append(("head-board-d46", hbs, (0.1, 0.5, 0.2)))
pl_d = cq.Plane(origin=w(disp_back_d, P["disp_off"]), xDir=(-1, 0, 0), normal=n)
pieces.append(("display-ND018-module", cq.Workplane(pl_d).box(P["disp_w"], P["disp_h"], P["disp_t"], centered=(True, True, False)), (0.02, 0.02, 0.03)))
pl_c = cq.Plane(origin=w(cam_lens_d - P["cam_body"][2], P["cam_s"]), xDir=(-1, 0, 0), normal=n)
pieces.append(("camera-module-8x8x5", cq.Workplane(pl_c).box(P["cam_body"][0], P["cam_body"][1], P["cam_body"][2], centered=(True, True, False)), (0.05, 0.05, 0.06)))
pl_w = cq.Plane(origin=w(hb_B - 3.3, P["hb_s"] + 1.5, 1.0), xDir=(-1, 0, 0), normal=n)
pieces.append(("esp32-wroom-1U", cq.Workplane(pl_w).box(19.2, 18.0, 3.3, centered=(True, True, False)), (0.15, 0.15, 0.18)))
zt = P["mic_z_top"]
pieces.append(("mics-board-d33", cq.Workplane("XY").circle(16.5).extrude(P["mic_t"]).translate((0, 0, zt - P["mic_t"])), (0.1, 0.5, 0.2)))
pieces.append(("button-d11", cq.Workplane("XY").circle(5.5).extrude(P["H"] - 101.0 - 0.0).translate((0, 0, 101.0)), (0.04, 0.04, 0.05)))
asm = cq.Assembly(name="grokball-skeleton-v2")
for nm, s, col in pieces:
    asm.add(s, name=nm, color=cq.Color(*col, 1.0))
asm.save(os.path.join(HERE, "grokball-skeleton-v2.step"), "STEP")
# interférences simples (boîtes englobantes de pièces internes uniquement)
def vol_inter(a, b):
    try: return a.intersect(b).val().Volume()
    except Exception: return 0.0
internal = [(nm, s) for nm, s, _ in pieces if nm not in ("base-shell_graphite", "filet-lumineux", "head-shell_ivory", "glass-face_smoke")]
coll = []
for i in range(len(internal)):
    for j in range(i + 1, len(internal)):
        v = vol_inter(internal[i][1], internal[j][1])
        if v > 0.5 and {internal[i][0], internal[j][0]} != {"motor-15BY-shaft", "pinion-z16"}: coll.append((internal[i][0], internal[j][0], round(v, 1)))
shellsol = {nm: s for nm, s, _ in pieces}
for nm, s in internal:
    for sh in ("base-shell_graphite", "head-shell_ivory"):
        v = vol_inter(s, shellsol[sh])
        if v > 0.5 and not (nm == "button-d11"): coll.append((nm, sh, round(v, 1)))
chk["collisions"] = coll
chk["zones"] = ZONES
json.dump(chk, open(os.path.join(OUT_B, "g3-phase1-checks.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in chk.items() if k != "zones"}, indent=1, ensure_ascii=False))
