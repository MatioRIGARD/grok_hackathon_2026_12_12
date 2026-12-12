
# Génère les assets PROVISOIRES (PLACEHOLDER) : ne doivent jamais finir dans le rendu final.
import numpy as np, trimesh, os, math
from PIL import Image, ImageDraw, ImageFont
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "assets", "placeholder")
os.makedirs(OUT, exist_ok=True)
R, ZC, ZCUT, H = 75.0, 60.0, 48.0, 135.0   # Ø150, H135, coupe z=48 (design/g1-concepts.md) ; pied Ø90 => centre à z=60
T = 2.5  # épaisseur coque : HYP placeholder
def rz(z, r=R): return math.sqrt(max(r*r-(z-ZC)**2, 0))
def shell_profile(z0, z1, n=48, closed_bottom=False):
    zs = np.linspace(z0, z1, n)
    outer = [(rz(z), z) for z in zs]
    inner = [(max(rz(z, R-T), 0.01), z) for z in zs[::-1]]
    pts = outer + inner
    if closed_bottom:
        pts = [(0.0, z0)] + outer + inner + [(0.0, z0+T)]
    pts.append(pts[0])
    return np.array(pts)
def revolve(prof):
    m = trimesh.creation.revolve(prof, sections=128)
    return m
Y_UP = trimesh.transformations.rotation_matrix(-math.pi/2, [1,0,0])  # z-up -> y-up, avant -Y -> +Z
def mat(c, rough=0.6):
    return trimesh.visual.material.PBRMaterial(baseColorFactor=c, roughnessFactor=rough, metallicFactor=0.0)
parts = {}
base = revolve(shell_profile(0.0, ZCUT-0.8, closed_bottom=True)); base.visual = trimesh.visual.TextureVisuals(material=mat([46,49,53,255])); parts["base"] = base
head = revolve(np.array([(rz(z), z) for z in np.linspace(ZCUT+0.8, H, 64)] + [(0.01, H-T)] + [(max(rz(z,R-T),0.01), z) for z in np.linspace(H-T, ZCUT+0.8, 64)] + [(rz(ZCUT+0.8), ZCUT+0.8)]))
head.visual = trimesh.visual.TextureVisuals(material=mat([236,232,222,255])); parts["tete"] = head
ring = trimesh.creation.annulus(r_min=rz(ZCUT)-3, r_max=rz(ZCUT)-0.3, height=1.6, sections=128); ring.apply_translation([0,0,ZCUT]); parts["filet"] = ring
def on_surface(z, radius, thick, name, proud=0.4):
    elev = math.asin((z-ZC)/R); rr = rz(z)
    c = trimesh.creation.cylinder(radius=radius, height=thick, sections=96)
    # orienter l'axe Z du cylindre selon la normale (avant = -Y)
    n = np.array([0, -math.cos(elev), math.sin(elev)])
    M = trimesh.geometry.align_vectors([0,0,1], n)
    c.apply_transform(M)
    c.apply_translation(np.array([0, -rr*1.0, z]) + n*(proud - thick/2 + 0.5))
    parts[name] = c
on_surface(88.0, 7.5, 2.0, "fenetre_camera")     # z=88, Ø15 (g1)
on_surface(68.0, 16.5, 1.2, "ecran")             # position + taille : HYP placeholder
pcb = trimesh.creation.cylinder(radius=40, height=1.6, sections=96); pcb.apply_translation([0,0,62]); parts["pcb"] = pcb
servo = trimesh.creation.box([23,12,29]); servo.apply_translation([0,0,14.5+3]); parts["servo"] = servo
bat = trimesh.creation.box([50,34,10]); bat.apply_translation([-18,10,8]); parts["batterie"] = bat
hp = trimesh.creation.cylinder(radius=14, height=6, sections=64); hp.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,[1,0,0])); hp.apply_translation([0,-55,18]); parts["haut_parleur"] = hp
cols = {"filet":[17,18,20,255],"fenetre_camera":[10,11,13,255],"ecran":[5,5,6,255],"pcb":[30,90,60,255],"servo":[40,40,44,255],"batterie":[90,90,96,255],"haut_parleur":[60,60,64,255]}
sc = trimesh.Scene()
for k, m in parts.items():
    m = m.copy(); m.apply_transform(Y_UP)
    if k in cols: m.visual = trimesh.visual.TextureVisuals(material=mat(cols[k]))
    sc.add_geometry(m, node_name="PLACEHOLDER_"+k, geom_name="PLACEHOLDER_"+k)
sc.export(os.path.join(OUT, "grokball-placeholder.glb"))
# PCB 3D provisoire
ps = trimesh.Scene()
b = trimesh.creation.cylinder(radius=40, height=1.6, sections=128); b.apply_transform(Y_UP); b.visual = trimesh.visual.TextureVisuals(material=mat([20,70,45,255],0.5)); ps.add_geometry(b, node_name="PLACEHOLDER_board")
rng = np.random.default_rng(7)
for i,(w,d,h) in enumerate([(18,25,3.2),(8,8,5),(6,6,1.2),(10,4,2),(5,5,1),(12,12,2.4)]):
    bx = trimesh.creation.box([w,d,h]); ang = i*1.05; rr = 0 if i==0 else 24
    bx.apply_translation([rr*math.cos(ang), rr*math.sin(ang), 0.8+h/2]); bx.apply_transform(Y_UP)
    bx.visual = trimesh.visual.TextureVisuals(material=mat([25,25,28,255],0.4)); ps.add_geometry(bx, node_name=f"PLACEHOLDER_U{i+1}")
ps.export(os.path.join(OUT, "pcb-placeholder.glb"))
# Couches PCB factices (PNG transparents, même cadrage)
S = 1024
try: F = ImageFont.truetype("/usr/share/fonts/truetype/sand-box/google/Space Grotesk/SpaceGrotesk-VariableFont_wght.ttf", 64); f2 = ImageFont.truetype("/usr/share/fonts/truetype/sand-box/google/Space Grotesk/SpaceGrotesk-VariableFont_wght.ttf", 34)
except Exception: F = f2 = ImageFont.load_default()
def layer(name, draw_fn):
    im = Image.new("RGBA", (S,S), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.ellipse([12,12,S-12,S-12], outline=(255,255,255,255), width=6)
    draw_fn(d)
    d.text((S/2, S/2-30), "PLACEHOLDER", fill=(255,80,80,255), font=F, anchor="mm")
    d.text((S/2, S/2+40), name, fill=(255,80,80,255), font=f2, anchor="mm")
    im.save(os.path.join(OUT, f"layer-{name.replace('.','_')}.png"))
rng = np.random.default_rng(3)
pads = [(rng.uniform(200,824), rng.uniform(200,824)) for _ in range(60)]
def inside(x,y): return (x-512)**2+(y-512)**2 < 430**2
def cu(d):
    for x,y in pads:
        if inside(x,y): d.rectangle([x-9,y-6,x+9,y+6], fill=(255,255,255,255))
    for i in range(40):
        x,y = pads[i%len(pads)]; x2,y2 = pads[(i*7+3)%len(pads)]
        if inside(x,y) and inside(x2,y2): d.line([(x,y),(x2,y),(x2,y2)], fill=(255,255,255,200), width=5)
def bcu(d):
    d.ellipse([60,60,S-60,S-60], fill=(255,255,255,90))
def silk(d):
    for x,y in pads[::4]:
        if inside(x,y): d.rectangle([x-26,y-20,x+26,y+20], outline=(255,255,255,255), width=3)
def crt(d):
    for x,y in pads[::3]:
        if inside(x,y): d.rectangle([x-34,y-28,x+34,y+28], outline=(255,255,255,200), width=2)
layer("B.Cu", bcu); layer("F.Cu", cu); layer("F.Courtyard", crt); layer("F.Silkscreen", silk)
# Visuels fixes provisoires (repli)
for nm in ["hero","eclatee","pcb3d","pcb-couches"]:
    im = Image.new("RGB", (1920,1080), (14,30,22)); d = ImageDraw.Draw(im)
    d.ellipse([660,240,1260,840], fill=(236,232,222)); d.rectangle([600,600,1320,900], fill=(14,30,22)); d.chord([660,240,1260,840], 37, 143, fill=(46,49,53))
    d.text((960,120), "PLACEHOLDER : " + nm, fill=(255,80,80), font=F, anchor="mm")
    im.save(os.path.join(OUT, f"still-{nm}.png"))
print("ok", os.listdir(OUT))
