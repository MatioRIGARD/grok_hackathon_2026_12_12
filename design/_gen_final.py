
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, Ellipse
from matplotlib.colors import to_rgb
D='/workspace/projects/orbe/design/'
IVOIRE='#ECE8DE'; GRAPH='#2E3135'; NOIR='#0B0C0E'; FACE='#141518'; WARM='#FFE6C4'

def shade_poly(ax, pts, color, nf, z=2, edge='#222'):
    pts=np.array(pts); poly=Polygon(pts, closed=True, transform=ax.transData, facecolor='none', edgecolor='none'); ax.add_patch(poly)
    x0,x1=pts[:,0].min(),pts[:,0].max(); z0,z1=pts[:,1].min(),pts[:,1].max()
    X,Z=np.meshgrid(np.linspace(x0,x1,600),np.linspace(z0,z1,600))
    N=nf(X,Z); L=np.array([-0.45,0.55,0.70]); L/=np.linalg.norm(L)
    d=np.clip(N[0]*L[0]+N[1]*L[1]+N[2]*L[2],0,1); s=0.42+0.62*d
    img=np.clip(np.array(to_rgb(color))[None,None,:]*s[...,None],0,1)
    im=ax.imshow(np.dstack([img,np.ones_like(d)]),extent=(x0,x1,z0,z1),origin='lower',zorder=z); im.set_clip_path(poly)
    ax.add_patch(Polygon(pts,closed=True,fill=False,edgecolor=edge,lw=0.8,zorder=z+1))
def sphn(cx,cz,R):
    def f(X,Z):
        nx=(X-cx)/R; nz=(Z-cz)/R; return (nx,nz,np.sqrt(np.clip(1-nx**2-nz**2,0,1)))
    return f
def band(cz,R,z1,z2,n=150):
    zs=np.linspace(z1,z2,n); xs=np.sqrt(np.clip(R**2-(zs-cz)**2,0,None)); return list(zip(xs,zs))+list(zip(-xs[::-1],zs[::-1]))
def dimv(ax,x,z1,z2,txt,side=1):
    ax.annotate('',xy=(x,z1),xytext=(x,z2),arrowprops=dict(arrowstyle='<->',lw=0.9,color='#444'))
    ax.text(x+side*2,(z1+z2)/2,txt,rotation=90,va='center',ha='left' if side>0 else 'right',fontsize=8.5,color='#222')
def dimh(ax,z,x1,x2,txt,off=-5):
    ax.annotate('',xy=(x1,z),xytext=(x2,z),arrowprops=dict(arrowstyle='<->',lw=0.9,color='#444'))
    ax.text((x1+x2)/2,z+off,txt,ha='center',va='top' if off<0 else 'bottom',fontsize=8.5,color='#222')
def setup(ax,title,xl=(-105,105),zl=(-16,172)):
    ax.set_xlim(*xl); ax.set_ylim(*zl); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(title,fontsize=11,fontweight='bold',loc='left')
    ax.plot([xl[0]+8,xl[1]-8],[0,0],color='#777',lw=1,zorder=0)
def ann(ax,xy,xyt,txt,c='#333'):
    ax.annotate(txt,xy=xy,xytext=xyt,fontsize=7.8,color=c,arrowprops=dict(arrowstyle='-',lw=0.6,color=c),zorder=20)
def box(ax,x1,z1,x2,z2,c,lab,fs=6.5,tc='k',rot=0):
    ax.add_patch(Rectangle((x1,z1),x2-x1,z2-z1,facecolor=c,edgecolor='#333',lw=0.7,zorder=6,alpha=0.95))
    ax.text((x1+x2)/2,(z1+z2)/2,lab,fontsize=fs,ha='center',va='center',color=tc,zorder=7,rotation=rot)

R=75; CZ=60; SPLIT=48; GAP=1.6
GLASS_T=0.8  # surépaisseur de la face galbée (≤ 1 mm)
def glass_arc(ax, glow=False, zo=9):
    """Face verre noir fumé Ø50 galbée : suit la sphère, dépasse de GLASS_T au plus.
    Centre sur le rayon passant par le centre de la face (z ≈ 88)."""
    phic=np.arctan2(FC_Z-CZ,FC_Y); half=np.arcsin(25.0/R)
    a=np.linspace(phic-half,phic+half,120)
    ro=R+GLASS_T; ri=R-0.6
    pts=[(ro*np.cos(t),CZ+ro*np.sin(t)) for t in a]+[(ri*np.cos(t),CZ+ri*np.sin(t)) for t in a[::-1]]
    ax.add_patch(Polygon(pts,closed=True,facecolor=FACE,edgecolor='#000',lw=0.5,zorder=zo))
    if glow:  # zone écran : de -5-10 à -5+10 le long de la face
        g0=np.arcsin(np.clip(-15/R,-1,1)); g1=np.arcsin(np.clip(5/R,-1,1))
        b=np.linspace(phic+g0,phic+g1,60); rg=R+GLASS_T/2
        ax.plot(rg*np.cos(b),CZ+rg*np.sin(b),color=WARM,lw=1.4,zorder=zo+1,solid_capstyle='butt')
def arc_pt(ds, rr=None):
    """point à ds mm d'arc du centre de la face, rayon rr"""
    phic=np.arctan2(FC_Z-CZ,FC_Y)+ds/R; rr=R+GLASS_T if rr is None else rr
    return np.array([rr*np.cos(phic),CZ+rr*np.sin(phic)])
def xs(z): return np.sqrt(max(R**2-(z-CZ)**2,0))
T=np.radians(20)
# face: centred on sphere surface at elevation +24 deg from equator? choose centre at z=88 front.
FC_Z=88; FC_Y=np.sqrt(R**2-(FC_Z-CZ)**2)
nrm=np.array([np.cos(T),np.sin(T)]); tg=np.array([-np.sin(T),np.cos(T)])
def front_pt(s_along, off=0.0):
    """point on face plane, s_along along the face's vertical tangent from centre"""
    c=np.array([FC_Y,FC_Z]); return c+s_along*tg+off*nrm
def eyes(ax, cx, cy, ang=0, s=1.0, expr='normal', col=WARM):
    a=np.radians(ang); ca,sa=np.cos(a),np.sin(a)
    def P(u,v): return (cx+s*(u*ca-v*sa), cy+s*(u*sa+v*ca))
    for u in (-5.0,5.0):
        x,y=P(u,0)
        if expr=='normal': ax.add_patch(Ellipse((x,y),4.2*s,6.0*s,angle=-ang,facecolor=col,zorder=12))
        elif expr=='blink': ax.add_patch(Ellipse((x,y),4.6*s,1.0*s,angle=-ang,facecolor=col,zorder=12))
        elif expr=='yawn': ax.add_patch(Ellipse((x,y),4.2*s,8.0*s,angle=-ang,facecolor=col,zorder=12))
        elif expr=='wink':
            if u<0: ax.add_patch(Ellipse((x,y),4.6*s,1.0*s,angle=-ang,facecolor=col,zorder=12))
            else: ax.add_patch(Ellipse((x,y),4.2*s,6.0*s,angle=-ang,facecolor=col,zorder=12))
def glass_front(ax, draw_eyes=True):
    # projected face: circle Ø50 seen front, squashed vertically by cos20
    c=np.array([FC_Y,FC_Z]); 
    h=25*np.cos(T)  # half height projected
    return h

fig=plt.figure(figsize=(30,9.2),dpi=120)
gs=fig.add_gridspec(1,4,width_ratios=[1,1.15,1.6,0.85],wspace=0.08)
axs=[fig.add_subplot(gs[i]) for i in range(4)]
# ---------- FACE ----------
ax=axs[0]; setup(ax,'Vue de face')
shade_poly(ax,band(CZ,R,0,SPLIT),GRAPH,sphn(0,CZ,R))
shade_poly(ax,band(CZ,R,SPLIT+GAP,135),IVOIRE,sphn(0,CZ,R))
# filet: dark smoked, with warm glow halo (état veille respiration / écoute shown lit softly)
w=xs(SPLIT+GAP/2)
for k,al in ((3.0,0.10),(2.0,0.18),(1.2,0.3)):
    ax.add_patch(Rectangle((-w,SPLIT-k/2+GAP/2),2*w,k,facecolor=WARM,alpha=al,lw=0,zorder=7))
ax.add_patch(Rectangle((-w,SPLIT),2*w,GAP,facecolor='#2a2620',edgecolor=WARM,lw=0.7,zorder=8))
# face glass Ø50 projected
hh=25*np.cos(T)
ax.add_patch(Ellipse((0,FC_Z),50,2*hh,facecolor=FACE,edgecolor='#050505',lw=1.2,zorder=9))
ax.add_patch(Ellipse((-9,FC_Z+hh*0.55),16,3.2,angle=-8,facecolor='#ffffff',alpha=0.10,lw=0,zorder=10))  # reflet
# screen active Ø32.4 in lower part of face, centre offset -5 along face
sc=front_pt(-5.0); scr_z=sc[1]
ax.add_patch(Ellipse((0,scr_z),32.4,32.4*np.cos(T),facecolor='#000000',edgecolor='#1f2024',lw=0.6,zorder=11))
eyes(ax,0,scr_z)
# camera at 12h: screen top edge along face at -5+16.2=11.2 ; gap 7 ; lens Ø4 -> centre 11.2+7+2=20.2
cam=front_pt(20.0)
ax.add_patch(Circle((0,cam[1]),2.0,facecolor='#05070c',edgecolor='#3a4256',lw=0.7,zorder=12))
ax.add_patch(Circle((-0.6,cam[1]+0.5),0.6,facecolor='#6f86b0',zorder=13))
led=front_pt(20.0); 
ax.add_patch(Circle((4.2,cam[1]),0.75,facecolor=WARM,edgecolor='#a88',lw=0.3,zorder=12))
# button at pole, seen as small ellipse at top
ax.add_patch(Ellipse((0,134.2),14,2.2,facecolor=NOIR,edgecolor='#000',lw=0.5,zorder=9))
# mics: 45° and 315° visible from front, on circle Ø40 around pole -> horizontal r=20
for sx in (-1,1):
    xm=sx*20/np.sqrt(2); rr=np.hypot(xm,0); zm=CZ+np.sqrt(R**2-20**2)
    ax.add_patch(Circle((xm,zm-0.6),1.5,facecolor='#d9d3c6',edgecolor='#9a948a',lw=0.5,zorder=9))
    ax.add_patch(Circle((xm,zm-0.6),0.5,facecolor='#111',zorder=10))
for i in range(6):
    z=16+i*3.4; ax.add_patch(Rectangle((-26,z),52,1.3,facecolor='#0b0b0c',zorder=9))
dimh(ax,160,-R,R,'Ø150',off=2)
ann(ax,(-1.5,cam[1]+1),(-104,122),'caméra à 12 h\n(sous la vitre)')
ann(ax,(4.2,cam[1]),(62,118),'voyant confidentialité\nØ1,5 dead-front')
ann(ax,(14,scr_z-8),(52,66),'écran rond ≈1,28"\nactif Ø32,4, yeux #FFE6C4')
ann(ax,(-22,FC_Z-6),(-104,98),'face unique en verre\nnoir fumé Ø50, +20°')
ann(ax,(14.1,CZ+np.sqrt(R**2-20**2)),(66,142),'4 micros en couronne\nØ40 autour du bouton')
ann(ax,(-3,134.6),(-104,140),'bouton Ø14 au pôle')
ann(ax,(w,SPLIT+0.8),(w+4,SPLIT-12),'filet noir fumé =\nvoyant d\'état (fixe)')
ax.text(0,11,'grille HP (1 haut-parleur)',fontsize=7,ha='center',color='#ccc',zorder=10)

# ---------- PROFIL ----------
ax=axs[1]; setup(ax,'Profil coté (avant → droite)',xl=(-125,112),zl=(-30,172))
shade_poly(ax,band(CZ,R,0,SPLIT),GRAPH,sphn(0,CZ,R))
shade_poly(ax,band(CZ,R,SPLIT+GAP,135),IVOIRE,sphn(0,CZ,R))
ax.add_patch(Rectangle((-w,SPLIT),2*w,GAP,facecolor='#2a2620',edgecolor=WARM,lw=0.7,zorder=8))
# face en verre galbée dans la sphère (arc, surépaisseur ≤ 1 mm)
glass_arc(ax, glow=True)
# button at pole concave
ax.add_patch(Polygon([(-7,134.67),(0,134.2),(7,134.67),(7,135.0),(-7,135.0)],facecolor=NOIR,zorder=9,closed=True))
# mic at 45 front
xm=20/np.sqrt(2); zm=CZ+np.sqrt(R**2-20**2)
ax.add_patch(Circle((xm,zm-0.4),1.2,facecolor='#333',zorder=9))
ax.add_patch(Rectangle((-xs(24)-1.2,21),3.5,8,facecolor=NOIR,edgecolor='#999',lw=0.5,zorder=10))
ax.annotate('USB-C (arrière, base fixe)',xy=(-xs(25)-1.2,25),xytext=(-122,14),fontsize=7.8,color='#333',ha='left',va='center',zorder=20,
   arrowprops=dict(arrowstyle='-',lw=0.6,color='#333'))
ann(ax,tuple(arc_pt(25)),(22,158),'face +20° vers la personne assise')
ann(ax,(xm,zm),(-30,158),'micros (couronne)')
ann(ax,(-58,92),(-104,118),'tête ivoire\n#ECE8DE')
ann(ax,(-62,32),(-122,32),'base graphite\n#2E3135')
dimv(ax,90,0,135,'H 135',1); dimv(ax,84,0,SPLIT,'base 48',-1); dimv(ax,99,SPLIT+GAP,135,'tête 85',1)
dimh(ax,-8,-xs(0),xs(0),'pied Ø90',off=-1)

# ---------- COUPE ----------
ax=axs[2]; setup(ax,'Coupe schématique (HYP encombrements)',xl=(-150,160),zl=(-34,172))
ax.add_patch(Polygon(band(CZ,R,0,SPLIT),facecolor='#d6d7d9',edgecolor='#222',lw=1.1,zorder=1))
ax.add_patch(Polygon(band(CZ,R,SPLIT+GAP,135),facecolor='#f6f3ea',edgecolor='#222',lw=1.1,zorder=1))
ax.add_patch(Rectangle((-w,SPLIT),2*w,GAP,facecolor='#2a2620',edgecolor=WARM,lw=0.7,zorder=3))
# LEDs under filet
for xx in np.linspace(-w+6,w-6,9): ax.add_patch(Rectangle((xx-1.2,SPLIT-3.2),2.4,1.6,facecolor=WARM,edgecolor='#886',lw=0.3,zorder=6))
box(ax,-52,3,52,6,'#555','',7,'w')
box(ax,-46,8,-16,13,'#e07070','',6)
box(ax,-14,13,14,40,'#c9a227','',7)
box(ax,-10,40,10,47,'#888','',6.5)
box(ax,-44,16,-14,19,'#1a1a1a','',6,'w')
box(ax,-18,47.6+1.6-0.0,18,57,'#b0b0b0','',6.5)
box(ax,56,17,62,39,'#6a8fd0','',6)
box(ax,-66,16,-57,30,'#333','',6,'w')
# face stack: screen module behind glass
glass_arc(ax)
# module écran derrière la face : suit la courbure (bande entre R-1,5 et R-4,5)
phic=np.arctan2(FC_Z-CZ,FC_Y)
g0=phic+np.arcsin(-23.5/R); g1=phic+np.arcsin(13.5/R)
b=np.linspace(g0,g1,60)
qs=[((R-1.5)*np.cos(t),CZ+(R-1.5)*np.sin(t)) for t in b]+[((R-4.5)*np.cos(t),CZ+(R-4.5)*np.sin(t)) for t in b[::-1]]
ax.add_patch(Polygon(qs,closed=True,facecolor='#111',edgecolor='#444',lw=0.6,zorder=8))
box(ax,22,66,27,98,'#2e9e5b','',6)
# button switch
box(ax,-7,126,7,131,'#333','',5.5,'w')
ax.add_patch(Polygon([(-7,134.67),(0,134.2),(7,134.67),(7,135.0),(-7,135.0)],facecolor=NOIR,zorder=9))
for sx in (-1,1):
    xm=sx*20/np.sqrt(2); zm=CZ+np.sqrt(R**2-20**2); ax.add_patch(Circle((xm,zm-2),1.6,facecolor='#444',zorder=8))
th=np.linspace(0.2,2*np.pi-0.2,80); ax.plot(-26+7*np.cos(th),50+5*np.sin(th),color='#d33',ls='--',lw=1.3,zorder=8)
# rappels vers l'extérieur, colonnes gauche et droite, ordonnées comme leurs cibles
def lead(xy,xyt,txt,c='#333',ha='right'):
    # texte + ligne de rappel partant du bord du texte côté pièce (jamais à travers un texte)
    t=ax.text(xyt[0],xyt[1],txt,fontsize=7.5,color=c,ha=ha,va='center',zorder=20)
    fig.canvas.draw(); bb=t.get_window_extent(fig.canvas.get_renderer())
    inv=ax.transData.inverted()
    (x0,_),(x1,_)=inv.transform([(bb.x0,bb.y0),(bb.x1,bb.y1)])
    xs_=x1+1.5 if ha=='right' else x0-1.5
    ax.plot([xs_,xy[0]],[xyt[1],xy[1]],color=c,lw=0.6,zorder=19)
    ax.plot([xy[0]],[xy[1]],marker='.',ms=2.5,color=c,zorder=19)
lead((0,128.5),(-79,156),'bouton + microswitch HYP')
lead((-29,17.5),(-79,128),'carte ESP32 HYP')
lead((-4,52),(-79,110),'butées mécaniques ±90°\n(ergot dans fente 200°)\n+ capteur Hall de départ')
lead((-31,53),(-79,84),'boucle de service du pivot :\n10–12 fils HYP (écran, caméra,\nbouton +2, micros ≈ +4)',c='#b22')
lead((0,43.5),(-79,60),'accouplement')
lead((-61.5,23),(-79,38),'USB-C + charge')
lead((-30,10.5),(-79,18),'batterie ≈50×34×10 HYP')
lead((-20,4.5),(-79,-2),'plancher lesté (lest acier ≈100 g HYP)')
phic=np.arctan2(FC_Z-CZ,FC_Y)
def rad(rr,ph): return (rr*np.cos(ph),CZ+rr*np.sin(ph))
lead(rad(R-3,phic+0.12),(80,160),'écran Ø37 HYP',ha='left')
lead(rad(R+GLASS_T,phic+0.22),(80,128),'face verre noir fumé Ø50,\ngalbée, affleurante (+20°)',ha='left')
lead((22,84),(80,110),'carte caméra',ha='left')
lead((10,53),(80,90),'moyeu / plateau de tête',ha='left')
lead((4,27),(80,70),'pas-à-pas 23×12×29 HYP',ha='left')
lead((w-8,SPLIT-2),(80,50),'LED RGB adressables\nsous le filet (base, fixes)',ha='left')
lead((56,28),(80,28),'HP Ø28',ha='left')
ax.text(104,-12,'base lourde\net basse',fontsize=8.5,color='#444',ha='center',va='center')

# ---------- DESSUS ----------
ax=axs[3]; setup(ax,'Vue de dessus de la tête',xl=(-95,95),zl=(-95,95))
th=np.linspace(0,2*np.pi,300)
ax.fill(R*np.cos(th),R*np.sin(th),color=IVOIRE,zorder=1); ax.plot(R*np.cos(th),R*np.sin(th),color='#222',lw=0.9,zorder=2)
ax.add_patch(Circle((0,0),7,facecolor=NOIR,edgecolor='#000',lw=0.8,zorder=5))
ax.text(0,0,'bouton\nØ14',fontsize=7,color='#ddd',ha='center',va='center',zorder=6)
tt=np.linspace(0,2*np.pi,100); ax.plot(20*np.cos(tt),20*np.sin(tt),ls=':',color='#999',lw=0.8,zorder=4)
for az in (45,135,225,315):
    a=np.radians(az); x=20*np.sin(a); y=20*np.cos(a)
    ax.add_patch(Circle((x,y),1.5,facecolor='#d9d3c6',edgecolor='#8a847a',lw=0.6,zorder=5))
    ax.add_patch(Circle((x,y),0.5,facecolor='#111',zorder=6))
    ax.text(x*1.35,y*1.35,f'{az}°',fontsize=7,ha='center',va='center',color='#333',zorder=6)
# face at front (+y up = front). draw face as band at top
ax.annotate('',xy=(0,90),xytext=(0,78),arrowprops=dict(arrowstyle='->',lw=1,color='#555'))
ax.text(3,84,'avant\n(face)',fontsize=7,color='#555',va='center')
ax.add_patch(Polygon([(-25,72),(25,72),(25,66),(-25,66)],facecolor=FACE,zorder=5))
ax.text(0,69,'face verre noir',fontsize=7,color='#ddd',ha='center',va='center',zorder=6)
ax.text(0,-84,'cercle Ø40 · ports : cuvette Ø3,0 × 0,3, trou Ø1,0',fontsize=7.5,ha='center',color='#333')
ax.text(0,-91,'azimut 0° = avant, sens horaire vu de dessus',fontsize=7,ha='center',color='#666')

fig.suptitle('orbe — Concept A « Perle coupée », G1 FIGÉE : accent noir, filet = voyant d\'état, bouton au pôle, face verre noir (écran + caméra), 4 micros',fontsize=13,fontweight='bold',x=0.01,ha='left')
fig.text(0.01,0.005,"Cotes en mm. HYP = hypothèse d'ordre de grandeur, à confirmer par @cad / @spark / @parts. Croquis conceptuel, pas une CAO. Filet représenté allumé (blanc chaud).",fontsize=8,color='#555')
fig.subplots_adjust(left=0.01,right=0.99,top=0.90,bottom=0.05,wspace=0.05); fig.savefig(D+'concept-a-final.png',facecolor='white',bbox_inches='tight'); plt.close(fig)
