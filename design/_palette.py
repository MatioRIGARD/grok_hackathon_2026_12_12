
import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
D='/workspace/projects/orbe/design/'
def lin(h):
    c=np.array([int(h[i:i+2],16)/255 for i in (1,3,5)])
    return [round(float(x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4),4) for x in c]
M=[
 dict(name="ivoire_tete",label="Tête ivoire, mat",baseColor="#ECE8DE",roughness=0.55,metallic=0.0),
 dict(name="graphite_base",label="Base graphite, mat",baseColor="#2E3135",roughness=0.65,metallic=0.0),
 dict(name="noir_accent",label="Noir accent, satiné (bouton)",baseColor="#0B0C0E",roughness=0.30,metallic=0.0),
 dict(name="filet_fume_translucide",label="Filet noir fumé translucide",baseColor="#1A1B1E",roughness=0.35,metallic=0.0,transmission=0.55,ior=1.49,note="éteint : filet noir ; allumé : voir etats_filet"),
 dict(name="face_verre_fume",label="Face verre noir fumé, brillant",baseColor="#141518",roughness=0.05,metallic=0.0,transmission=0.25,ior=1.49,note="transmission faible : l'écran éteint disparaît dans le noir ; HYP 0,25 à ajuster au rendu"),
 dict(name="ecran_fond",label="Écran AMOLED, fond noir",baseColor="#000000",roughness=0.10,metallic=0.0,emission="#000000",emissionStrength=0.0,note="v2 : AMOLED, le noir est un pixel éteint (émission 0, pas de rétroéclairage) ; yeux et graphismes émissifs #FFE6C4"),
 dict(name="pcb_masque_noir",label="PCB, masque noir mat",baseColor="#141414",roughness=0.60,metallic=0.0),
 dict(name="pcb_enig",label="PCB, cuivre / ENIG",baseColor="#C9A55B",roughness=0.30,metallic=1.0),
 dict(name="acier_pas_a_pas",label="Pas-à-pas 15BY, acier (si visible)",baseColor="#B8BCC2",roughness=0.40,metallic=1.0),
]
for m in M: m["baseColorLinear"]=lin(m["baseColor"])
E=[
 dict(etat="veille",emission="#FFE6C4",emissionStrength=0.10,comportement="éteint, ou respiration très lente à 10 %"),
 dict(etat="ecoute",emission="#E8F4FF",emissionStrength=1.0,comportement="pulsation, synchronisée avec l'onde de l'écran"),
 dict(etat="reflexion",emission="#E8F4FF",emissionStrength=0.8,comportement="rotation douce d'un segment lumineux autour de l'anneau"),
 dict(etat="erreur_batterie_faible",emission="#FF5A1F",emissionStrength=0.9,comportement="rouge orangé fixe ou clignotement lent"),
]
for e in E: e["emissionLinear"]=lin(e["emission"])
P=dict(etat="confidentialite_camera",emission="#FFB000",emissionStrength=0.8,comportement="point Ø1,5 dead-front ambre 590 nm, câblé en matériel sur l'alimentation caméra")
P["emissionLinear"]=lin(P["emission"])
S=dict(element="yeux_ecran",emission="#FFE6C4",emissionStrength=1.2,fond="#000000",fondEmission=0.0,panneau="AMOLED NoseDisplay ND018AMC466466-B02, CO5300 (HYP), 466×466, zone active Ø43,76",luminanceMaxCdM2=700,luminanceVisibleCdM2_verre25pct=175,note="luminance max d'après la fiche NoseDisplay ND018AMC466466 (variante C') ; 175 = 700 × transmission du verre 0,25 (calcul), HYP",accents="accents d'état identiques à l'anneau")
S["emissionLinear"]=lin(S["emission"])
SC=dict(unite="mm",origine="plan de pose, axe du pivot = z",objet="sphère Ø115 centrée z 46, hauteur 103,5, pied Ø69",camera_plan_large_mm=420,camera_gros_plan_mm=220,camera_ecran_mm=120,focale_mm_plein_format=50,champ_horizontal_plan_large_mm=300,lumiere_cle_mm=dict(distance=400,azimut_deg=45,elevation_deg=35,taille_softbox=300),lumiere_contour_mm=dict(distance=500,derriere=True),note="HYP. Concept A (Ø150) : réutiliser un cadrage A en multipliant les distances par 0,767. Le champ du plan large vaut ≈ 2,6 × Ø115.")
out=dict(projet="orbe",v2="v2 G1b figée 12/12/2026, rév. composants (NoseDisplay, 15BY, confidentialité ambre #FFB000) : boule Ø115, AMOLED 1,75\" (noir écran émission 0), pas-à-pas à la place du servo, échelle de scène en mm",version="v2 (G1b figée)",date="2026-12-12",
 convention="baseColor et emission en hex sRGB ; *Linear = sRGB linéarisé (0-1), à utiliser si le moteur attend des valeurs linéaires. roughness/metallic = PBR metallic-roughness (Blender Principled BSDF, three.js MeshStandardMaterial / MeshPhysicalMaterial pour transmission).",
 materiaux=M,etats_filet=E,voyant_confidentialite=P,ecran=S,scene_mm=SC,
 eclairage_video=["Fond gris neutre clair (#D9D9D6) ou dégradé sombre (#1C1D20) selon le plan ; pas de fond coloré.","HDRI studio neutre (gris/blanc), rotation choisie pour un reflet doux sur la face en verre.","Lumière de contour (rim) froide et faible derrière l'objet pour détacher la tête ivoire et le filet du fond."])
json.dump(out,open(D+'palette-rendu.json','w'),ensure_ascii=False,indent=2)

# palette image
fig=plt.figure(figsize=(14,7.6),dpi=120); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,140); ax.set_ylim(-1,76); ax.axis('off')
fig.patch.set_facecolor('#F4F3F0')
ax.text(3,72,'orbe — palette de rendu v2 (G1b figée) : matériaux PBR',fontsize=15,fontweight='bold')
for i,m in enumerate(M):
    x=3+(i%5)*27.5; y=47-(i//5)*23
    ax.add_patch(FancyBboxPatch((x,y),24,13,boxstyle='round,pad=0.2,rounding_size=1.2',facecolor=m['baseColor'],edgecolor='#888',lw=0.8))
    ax.text(x,y-2.6,m['label'],fontsize=9,fontweight='bold',va='top')
    extra=f"  T {m['transmission']}" if 'transmission' in m else ""
    ax.text(x,y-5.4,f"{m['baseColor']}  rug. {m['roughness']}  mét. {m['metallic']}{extra}",fontsize=8,va='top',color='#333')
ax.text(3,12.6,"Filet lumineux — couleurs d'émission par état",fontsize=11,fontweight='bold')
for i,e in enumerate(E):
    x=3+i*27.5
    ax.add_patch(FancyBboxPatch((x,4.2),24,6,boxstyle='round,pad=0.2,rounding_size=1.2',facecolor=e['emission'],edgecolor='#888',lw=0.8,alpha=max(e['emissionStrength'],0.35)))
    ax.text(x,3.2,f"{e['etat'].replace('_',' ')}  {e['emission']}  ×{e['emissionStrength']}",fontsize=8.5,va='top')
x=3+4*27.5
ax.add_patch(FancyBboxPatch((x,4.2),24,6,boxstyle='round,pad=0.2,rounding_size=1.2',facecolor='#000',edgecolor='#888',lw=0.8))
ax.text(x+12,7.2,'yeux',fontsize=11,color='#FFE6C4',ha='center',va='center',fontweight='bold')
ax.text(x,3.2,"yeux écran #FFE6C4 · confidentialité ambre #FFB000",fontsize=8.5,va='top')
ax.text(3,0.2,"v2 : écran AMOLED (noir = émission 0), pas-à-pas à la place du servo. Détail : palette-rendu.json / palette-rendu.md",fontsize=8,color='#555')
fig.savefig(D+'palette-rendu.png',facecolor=fig.get_facecolor()); plt.close(fig)

# expressions : écran AMOLED rond, zone active Ø43,8, 466×466 px (v2)
from matplotlib.patches import Circle, Ellipse, Arc
K=43.76/32.4
fig,axs=plt.subplots(1,4,figsize=(14,4.4),dpi=120); fig.patch.set_facecolor('#E9E8E4')
W='#FFE6C4'
def scr(ax,title):
    ax.set_xlim(-27,27); ax.set_ylim(-34,29); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Circle((0,0),21.9,facecolor='#000',edgecolor='#222',lw=1)); ax.set_title(title,fontsize=11,fontweight='bold')
    ax.text(0,25.2,'Ø43,76 · 466 × 466 px',fontsize=7.5,color='#555',ha='center')
def eye(ax,x,y,w,h,ang=0): ax.add_patch(Ellipse((x*K,y*K),w*K,h*K,angle=ang,facecolor=W,lw=0))
ax=axs[0]; scr(ax,'1 · « Je suis là »')
eye(ax,-5,0,4.2,6); eye(ax,5,0,4.2,6)
ax.annotate('',xy=(9*K,-10*K),xytext=(2*K,-10*K),arrowprops=dict(arrowstyle='->',color='#9fb8c8',lw=1.2))
ax.text(0,-23.4,'pupilles anticipent\nla rotation',color='#555',fontsize=7.5,ha='center',va='top')
ax=axs[1]; scr(ax,'2 · « Pause ! »')
eye(ax,-5,0,4.2,8.2); eye(ax,5,0,4.2,8.2)
ax.add_patch(Arc((0,0),29*K,29*K,theta1=60,theta2=330,color='#E8F4FF',lw=1.6))
ax.text(0,-23.4,"bâillement + arc de minuteur\npuis clin d'œil",color='#555',fontsize=7.5,ha='center',va='top')
ax=axs[2]; scr(ax,"3 · « Je t'écoute »")
for r,a in ((4,1),(7,0.6),(10,0.3)): ax.add_patch(Circle((0,0),r*K,fill=False,edgecolor=W,lw=1.6,alpha=a))
ax.text(0,-23.4,'les yeux fondent en onde\nqui pulse avec la voix',color='#555',fontsize=7.5,ha='center',va='top')
ax=axs[3]; scr(ax,'Bonus · « Redresse-toi »')
eye(ax,-5,-1.2,4.2,6,ang=-18); eye(ax,5,1.2,4.2,6,ang=-18)
ax.annotate('',xy=(-11*K,7*K),xytext=(-11*K,-2*K),arrowprops=dict(arrowstyle='->',color='#FF5A1F',lw=1.4))
ax.text(0,-23.4,"les yeux penchent du côté\noù la personne s'affaisse",color='#555',fontsize=7.5,ha='center',va='top')
fig.suptitle('orbe v2 — expressions écran AMOLED (fond noir pur = pixels éteints, marge 24 px, yeux blanc chaud #FFE6C4)',fontsize=12,x=0.01,ha='left')
fig.tight_layout(rect=(0,0,1,0.93)); fig.savefig(D+'expressions-ecran.png',facecolor=fig.get_facecolor()); plt.close(fig)
print('ok')
