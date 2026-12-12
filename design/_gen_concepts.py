
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, FancyBboxPatch
from matplotlib.colors import to_rgb

def shade_poly(ax, pts, color, normal_fn, z=2):
    pts=np.array(pts); poly=Polygon(pts, closed=True, transform=ax.transData, facecolor='none', edgecolor='none')
    ax.add_patch(poly)
    x0,x1=pts[:,0].min(),pts[:,0].max(); z0,z1=pts[:,1].min(),pts[:,1].max()
    X,Z=np.meshgrid(np.linspace(x0,x1,500),np.linspace(z0,z1,500))
    N=normal_fn(X,Z)  # (nx,nz,ny)
    L=np.array([-0.45,0.55,0.70]); L/=np.linalg.norm(L)
    d=np.clip(N[0]*L[0]+N[1]*L[1]+N[2]*L[2],0,1)
    s=0.42+0.62*d
    rgb=np.array(to_rgb(color)); img=np.clip(rgb[None,None,:]*s[...,None],0,1)
    # light rim
    im=ax.imshow(np.dstack([img,np.ones_like(d)]),extent=(x0,x1,z0,z1),origin='lower',zorder=z,aspect='equal')
    im.set_clip_path(poly)
    ax.add_patch(Polygon(pts,closed=True,fill=False,edgecolor='#222',lw=0.8,zorder=z+1))

def sph_normal(cx,cz,R):
    def f(X,Z):
        nx=(X-cx)/R; nz=(Z-cz)/R; ny=np.sqrt(np.clip(1-nx**2-nz**2,0,1)); return (nx,nz,ny)
    return f
def cyl_normal(cx,R):
    def f(X,Z):
        nx=np.clip((X-cx)/R,-1,1); return (nx,0*nx,np.sqrt(1-nx**2))
    return f
def sph_band(cz,R,z1,z2,n=120):
    zs=np.linspace(z1,z2,n); xs=np.sqrt(np.clip(R**2-(zs-cz)**2,0,None))
    return list(zip(xs,zs))+list(zip(-xs[::-1],zs[::-1]))
def dimv(ax,x,z1,z2,txt,side=1):
    ax.annotate('',xy=(x,z1),xytext=(x,z2),arrowprops=dict(arrowstyle='<->',lw=0.9,color='#444'))
    ax.text(x+side*2,(z1+z2)/2,txt,rotation=90,va='center',ha='left' if side>0 else 'right',fontsize=8.5,color='#222')
def dimh(ax,z,x1,x2,txt,off=-5):
    ax.annotate('',xy=(x1,z),xytext=(x2,z),arrowprops=dict(arrowstyle='<->',lw=0.9,color='#444'))
    ax.text((x1+x2)/2,z+off,txt,ha='center',va='top' if off<0 else 'bottom',fontsize=8.5,color='#222')
def setup(ax,title,xl=(-100,100),zl=(-14,160)):
    ax.set_xlim(*xl); ax.set_ylim(*zl); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(title,fontsize=11,fontweight='bold',loc='left')
    ax.plot([xl[0]+8,xl[1]-8],[0,0],color='#777',lw=1,zorder=0)
def box(ax,x1,z1,x2,z2,c,lab=None,fs=7,tc='k',ha='center'):
    ax.add_patch(Rectangle((x1,z1),x2-x1,z2-z1,facecolor=c,edgecolor='#333',lw=0.7,zorder=6,alpha=0.95))
    if lab: ax.text((x1+x2)/2,(z1+z2)/2,lab,fontsize=fs,ha='center',va='center',color=tc,zorder=7,rotation=(90 if 'ESP32' in lab else 0))
def win(ax,cx,cz,tilt,half,col='#0A0B0D'):
    t=np.radians(tilt); n=np.array([np.cos(t),np.sin(t)]); tg=np.array([-np.sin(t),np.cos(t)]); c=np.array([cx,cz])
    pts=[c-half*tg,c+half*tg,c+half*tg+1.6*n,c-half*tg+1.6*n]
    ax.add_patch(Polygon(pts,facecolor=col,edgecolor='#000',lw=0.6,zorder=9))

def fig_concept(name,title,build):
    fig,axs=plt.subplots(1,3,figsize=(17,7.2),dpi=120,gridspec_kw={'width_ratios':[1,1,1.25]})
    build(axs); fig.suptitle(title,fontsize=14,fontweight='bold',x=0.01,ha='left')
    fig.text(0.01,0.01,"Cotes en mm. HYP = hypothèse d'ordre de grandeur, à confirmer par @cad / @spark / @parts. Croquis conceptuel, pas une CAO.",fontsize=8,color='#555')
    fig.tight_layout(rect=(0,0.03,1,0.95)); fig.savefig('/workspace/projects/orbe/design/'+name,facecolor='white',bbox_inches='tight'); plt.close(fig)

# ---------------- CONCEPT A ----------------
R=75; CZ=60; SPLIT=48; GAP=1.6
HEAD='#ECE8DE'; BASE='#2E3135'; MINT='#3DDC97'
def xs(z,cz=CZ,R=R): return np.sqrt(R**2-(z-cz)**2)
def buildA(axs):
    # face
    ax=axs[0]; setup(ax,'Vue de face (caméra vers la personne)')
    shade_poly(ax,sph_band(CZ,R,0,SPLIT),BASE,sph_normal(0,CZ,R))
    shade_poly(ax,sph_band(CZ,R,SPLIT+GAP,135),HEAD,sph_normal(0,CZ,R))
    ax.add_patch(Rectangle((-xs(SPLIT+GAP/2),SPLIT),2*xs(SPLIT+GAP/2),GAP,facecolor=MINT,zorder=8))
    ax.add_patch(Circle((0,88),7.5,facecolor='#0A0B0D',edgecolor='#555',lw=1.2,zorder=9))
    ax.add_patch(Circle((0,88),2.5,facecolor='#1d2a44',zorder=10)); ax.add_patch(Circle((-1,89),0.8,facecolor='#8aa',zorder=11))
    ax.add_patch(Circle((0,77),1.6,facecolor='#FFD9A0',edgecolor='#a60',lw=0.5,zorder=10)); ax.text(5,76,'voyant',fontsize=7,va='center')
    for sx in (-1,1):
        for dz in (0,3.5): ax.add_patch(Circle((sx*24,104+dz),0.9,facecolor='#222',zorder=10))
    ax.text(0,112,'2 micros (trous Ø1,0)',fontsize=7,ha='center',color='#333')
    for i in range(6):
        z=16+i*3.4; ax.add_patch(Rectangle((-26,z),52,1.3,facecolor='#0d0d0d',zorder=9))
    ax.text(0,11,'grille HP (fentes 1,3 mm)',fontsize=7,ha='center',color='#ddd',zorder=10)
    dimh(ax,-6,-xs(0)  ,xs(0),'pied Ø90 (plat)',off=-1); dimh(ax,150,-R,R,'Ø150',off=2)
    ax.text(R+4,SPLIT,'plan de séparation',fontsize=8,color='#0a7',va='center')
    # profil
    ax=axs[1]; setup(ax,'Profil coté (avant → droite)')
    shade_poly(ax,sph_band(CZ,R,0,SPLIT),BASE,sph_normal(0,CZ,R))
    shade_poly(ax,sph_band(CZ,R,SPLIT+GAP,135),HEAD,sph_normal(0,CZ,R))
    ax.add_patch(Rectangle((-xs(SPLIT+GAP/2),SPLIT),2*xs(SPLIT+GAP/2),GAP,facecolor=MINT,zorder=8))
    win(ax,xs(88),88,20,7.5); ax.add_patch(Circle((xs(77)+0.5,77),1.6,facecolor='#FFD9A0',zorder=10))
    ax.add_patch(Circle((xs(108)-0.3,108),1,facecolor='#222',zorder=10))
    ax.add_patch(FancyBboxPatch((-xs(24)-1,22),4,9,boxstyle='round,pad=0.3',facecolor='#111',edgecolor='#aaa',lw=0.6,zorder=10))
    ax.annotate('USB-C (arrière, base fixe)',xy=(-xs(26),26),xytext=(-98,6),fontsize=8,arrowprops=dict(arrowstyle='-',lw=0.6))
    ax.annotate('caméra, inclinée +20°',xy=(xs(88),90),xytext=(40,150),fontsize=8,arrowprops=dict(arrowstyle='-',lw=0.6))
    ax.annotate('micros',xy=(xs(108),109),xytext=(48,128),fontsize=8,arrowprops=dict(arrowstyle='-',lw=0.6))
    dimv(ax,-86,0,135,'H 135',-1); dimv(ax,-80,0,SPLIT,'base 48',-1); dimv(ax,92,SPLIT+GAP,135,'tête 85',1)
    # coupe
    ax=axs[2]; setup(ax,'Coupe schématique (HYP encombrements)',xl=(-100,130))
    for pts,c in ((sph_band(CZ,R,0,SPLIT),'#d9dadc'),(sph_band(CZ,R,SPLIT+GAP,135),'#f6f3ea')): ax.add_patch(Polygon(pts,facecolor=c,edgecolor='#222',lw=1.1,zorder=1))
    ax.add_patch(Rectangle((-xs(SPLIT+GAP/2),SPLIT),2*xs(SPLIT+GAP/2),GAP,facecolor=MINT,zorder=3))
    box(ax,-11.5,7,11.5,36,'#c9a227','servo 180°\n23×12×29 HYP',6.5)
    box(ax,-8,36,8,47,'#888','palonnier',6.5)
    box(ax,-16,47,16,57,'#b0b0b0','moyeu tête',6.5)
    box(ax,-52,3,-18,13,'#e07070','LiPo ≈50×34×10\nHYP',6.5)
    box(ax,16,3,52,10,'#555','lest acier ≈100 g HYP',6.5,'w')
    box(ax,56,17,62,39,'#6a8fd0','HP Ø28\n(face avant)',6,'k')
    box(ax,-66,16,-56,30,'#444','USB-C\n+ chargeur',6,'w')
    box(ax,40,76,46,118,'#2e9e5b','ESP32+cam\n≈27×40 HYP',6,'w')
    win(ax,xs(88),88,20,7.5); ax.add_patch(Circle((50.5,108),1.8,facecolor='#222',zorder=9))
    t=np.linspace(0,2*np.pi,60); ax.plot(18+4*np.cos(t)*0+7*np.sin(t)*0,0*t,lw=0)
    th=np.linspace(0.2,2*np.pi-0.2,80); ax.plot(-24+12*np.cos(th)*0.6+0,44+8*np.sin(th)*0.6-0,color='#d33',ls='--',lw=1.3,zorder=8)
    ax.annotate('câbles 4–6 fils :\nboucle de service ±90°',xy=(-24,50),xytext=(-98,100),fontsize=7.5,arrowprops=dict(arrowstyle='-',lw=0.6,color='#d33'))
    ax.annotate('butée : fin de course du servo\n+ ergot dans fente 200°',xy=(0,50),xytext=(60,150),fontsize=7.5,arrowprops=dict(arrowstyle='-',lw=0.6))
    ax.text(95,24,'base\nlourde\net basse',fontsize=9,color='#444',ha='center',va='center')
    ax.text(0,150,'',fontsize=1)
fig_concept('concept-a-cotes.png','Concept A « Perle coupée » : sphère Ø150 tronquée, tête-calotte sur base-coupelle, plan de séparation net',buildA)

# ---------------- CONCEPT B ----------------
RH=48; CH=92; BH=38; NECK=6; BR=50
HB='#2A2D31'; PLINTH='#DCD5C6'; ALU='#B9BEC6'
def buildB(axs):
    def draw(ax,cut=False):
        base=[(-BR,0),(BR,0),(BR,BH-7)]+[(BR-7+7*np.cos(a),BH-7+7*np.sin(a)) for a in np.linspace(0,np.pi/2,10)]+[(-BR+7,BH),]+[(-BR+7-7*np.sin(a),BH-7+7*np.cos(a)) for a in np.linspace(0,np.pi/2,10)]
        if cut: ax.add_patch(Polygon(base,facecolor='#e9e5da',edgecolor='#222',lw=1.1,zorder=1)); return
        shade_poly(ax,base,PLINTH,cyl_normal(0,BR))
        shade_poly(ax,[(-17,BH-0.5),(17,BH-0.5),(17,BH+NECK+2),(-17,BH+NECK+2)],ALU,cyl_normal(0,17),z=3)
        shade_poly(ax,sph_band(CH,RH,BH+NECK,CH+RH),HB,sph_normal(0,CH,RH),z=4)
    ax=axs[0]; setup(ax,'Vue de face (caméra vers la personne)'); draw(ax)
    zc=100
    ax.add_patch(Circle((0,zc),9.5,facecolor='#3b3f45',edgecolor='#999',lw=1,zorder=9)); ax.add_patch(Circle((0,zc),6.8,facecolor='#050506',edgecolor='#000',zorder=10))
    ax.add_patch(Circle((-2,zc+2),1.2,facecolor='#789',zorder=11))
    th=np.linspace(0,2*np.pi,100); ax.plot(12.5*np.cos(th),zc+12.5*np.sin(th),color='#FFD9A0',lw=2,zorder=9)
    ax.text(15,zc-11,'anneau voyant',fontsize=7)
    for sx in (-1,1): ax.add_patch(Circle((sx*20,zc+17),0.9,facecolor='#aaa',zorder=10))
    ax.text(0,zc+26,'2 micros',fontsize=7,ha='center',color='#ccc',zorder=10)
    for i in range(5): ax.add_patch(Rectangle((-22,9+i*4.2),44,1.5,facecolor='#555',zorder=9))
    ax.text(0,4.2,'grille HP',fontsize=7,ha='center',color='#333',zorder=10)
    dimh(ax,150,-RH,RH,'tête Ø96',off=2); dimh(ax,-8,-BR,BR,'socle Ø100',off=-1)
    ax.text(RH+3,BH+NECK/2,'cou alu Ø34 =\nplan de séparation',fontsize=8,color='#a60',va='center')
    ax=axs[1]; setup(ax,'Profil coté (avant → droite)'); draw(ax)
    win(ax,np.sqrt(RH**2-(zc-CH)**2),zc,15,9)
    ax.add_patch(FancyBboxPatch((-BR-0.5,15),2.5,9,boxstyle='round,pad=0.3',facecolor='#111',edgecolor='#aaa',lw=0.6,zorder=10))
    ax.annotate('USB-C (arrière, socle fixe)',xy=(-BR,19),xytext=(-98,4),fontsize=8,arrowprops=dict(arrowstyle='-',lw=0.6))
    ax.annotate('caméra +15°',xy=(48,zc),xytext=(55,150),fontsize=8,arrowprops=dict(arrowstyle='-',lw=0.6))
    ax.add_patch(Circle((10,CH+RH-0.2),0.1)); 
    dimv(ax,-62,0,CH+RH,'H 140',-1); dimv(ax,62,0,BH,'socle 38',1); dimv(ax,62,BH+NECK,CH+RH,'tête 96',1)
    ax=axs[2]; setup(ax,'Coupe schématique (HYP encombrements)',xl=(-100,130)); draw(ax,cut=True)
    ax.add_patch(Polygon(sph_band(CH,RH,BH+NECK,CH+RH),facecolor='#cfd2d6',edgecolor='#222',lw=1.1,zorder=1))
    ax.add_patch(Polygon(sph_band(CH,RH-2.2,BH+NECK+1,CH+RH-2.2),facecolor='#f7f7f5',edgecolor='none',zorder=1.5))
    box(ax,-17,BH-1,17,BH+NECK+2,ALU,None); ax.text(24,BH+3,'cou Ø34',fontsize=7,va='center')
    box(ax,-11.5,5,11.5,34,'#c9a227','servo 180°\n23×12×29 HYP',6.5)
    box(ax,-8,34,8,BH+NECK+8,'#888','arbre',6)
    box(ax,-46,3,-14,13,'#e07070','LiPo ≈50×34×10 HYP',6,'k')
    box(ax,14,3,46,11,'#555','lest ≈80 g HYP',6.5,'w')
    box(ax,26,16,36,34,'#6a8fd0','HP Ø28',6)
    box(ax,-48,15,-40,29,'#444','USB-C',6,'w')
    box(ax,32,82,38,122,'#2e9e5b','ESP32+cam\n≈27×40 HYP',6,'w')
    win(ax,np.sqrt(RH**2-(zc-CH)**2),zc,15,9)
    th=np.linspace(0.2,2*np.pi-0.2,80); ax.plot(-26+7*np.cos(th),BH+16+9*np.sin(th),color='#d33',ls='--',lw=1.3,zorder=8)
    ax.annotate('fils dans le cou creux :\nboucle ±90°, 4–6 fils',xy=(-26,BH+25),xytext=(-98,110),fontsize=7.5,arrowprops=dict(arrowstyle='-',lw=0.6,color='#d33'))
    ax.annotate('butée : ergot dans fente 200°\n(sur le cou) + fin de course servo',xy=(14,BH+3),xytext=(52,18),fontsize=7.5,arrowprops=dict(arrowstyle='-',lw=0.6))
    ax.text(70,70,'tête à ~65 g HYP\nsur appui Ø34 :\nrisque de jeu',fontsize=8,color='#444')
fig_concept('concept-b-cotes.png','Concept B « Œil sur socle » : tête-sphère Ø96 pleine, cou alu visible, socle cylindrique Ø100',buildB)
