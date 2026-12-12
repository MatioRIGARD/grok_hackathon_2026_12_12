# -*- coding: utf-8 -*-
"""orbe — G1b : variantes V1 (Ø150) / V2 (Ø115) + référence concept A. Génère g1b-v1.png, g1b-v2.png, g1b-comparatif.png, g1b-variantes.md.
Indépendant de _gen_final.py (qui n'est pas importé : il écrit concept-a-final.png à l'import)."""
import json, sys
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, Ellipse
from matplotlib.colors import to_rgb
D='/workspace/projects/orbe/design/'
IVOIRE='#ECE8DE'; GRAPH='#2E3135'; NOIR='#0B0C0E'; FACE='#141518'; WARM='#FFE6C4'
FS=7.5            # police des étiquettes (pt) ; minimum 7
S=0.0335          # échelle commune : pouces par mm (1 mm = 0,0335 in), identique pour tous les PNG
WALL=2.5          # épaisseur de coque HYP
GLASS_T=2.5       # épaisseur du verre HYP

# ---------------------------------------------------------------- paramètres
A=dict(name='Concept A (réf.)',R=75.0,cz=60.0,cut=48.0,fente=1.6,glass_d=50.0,elev=21.9,
       act=32.4,mod_d=35.6,mod_t=2.0,b0=-5.0,cam_u=20.0,led_dx=4.2,btn=14.0,ring=40.0,flat=90.0,
       screen='1,28" GC9A01 (240²)',pcb_res=2.0)
V1=dict(name='V1 — Ø150, écran 2,1"',R=75.0,cz=60.0,cut=48.0,fente=1.6,glass_d=68.0,elev=23.0,
        act=53.3,mod_d=56.0,mod_t=2.5,b0=-4.0,cam_u=None,led_dx=7.0,btn=14.0,ring=40.0,flat=90.0,
        screen='D. iFuture GC9B72 2,1" (SPI, 360²)',pcb_res=3.0,
        batt=(50.0,7.3),batt_txt='LiPo 2500 mAh 50×60×7,3 (Adafruit 328, BOM)',lest=(70.0,3.3),floor=2.5,
        hp=28.0,hp_t=5.0,motor_h=19.0,motor_shaft=9.5,ee=3.0,fallback=43.76)
V2=dict(name='V2 — Ø115, écran AMOLED 1,75"',R=57.5,cz=46.0,cut=36.8,fente=1.2,glass_d=56.0,elev=25.0,
        act=43.8,mod_d=46.35,mod_t=0.8,b0=-3.0,cam_u=None,led_dx=6.0,btn=11.0,ring=30.0,flat=69.0,
        screen='C. Viewe AMOLED 1,75" (CO5300, QSPI, 466²)',pcb_res=2.5,
        batt=(40.0,6.0),batt_txt='LiPo plat 40×50×6 ≈ 1000–1200 mAh (type 604050, HYP)',lest=(56.0,2.5),floor=2.0,
        hp=28.0,hp_t=5.0,motor_h=19.0,motor_shaft=9.5,ee=3.0)

def geom(v):
    g={}
    R=v['R']; cz=v['cz']; e=np.radians(v['elev']); c=v['glass_d']/2
    g['e']=e; g['c']=c; g['alpha']=np.arcsin(c/R); g['Ri']=R-WALL
    g['H']=cz+R; g['head_bottom']=v['cut']+v['fente']
    g['z_c']=cz+R*np.sin(e)                     # centre du verre (surface)
    g['z_bot']=cz+R*np.sin(e-g['alpha']); g['z_top']=cz+R*np.sin(e+g['alpha'])
    g['marge']=g['z_bot']-g['head_bottom']
    ra=v['act']/2; rm=v['mod_d']/2
    cam_u=v['cam_u'] if v['cam_u'] is not None else (v['b0']+ra+c)/2
    g['cam_u']=cam_u
    g['lens_clear_act']=cam_u-2.0-(v['b0']+ra); g['lens_clear_rim']=c-(cam_u+2.0)
    g['mod_bottom_margin']=c-(abs(v['b0'])+rm)
    g['act_bottom_margin']=c-(abs(v['b0'])+ra)
    g['ratio_d']=v['act']/(2*R); g['ratio_s']=g['ratio_d']**2
    g['glass_ratio']=v['glass_d']/(2*R)
    Ri=g['Ri']; reff=abs(v['b0'])+rm
    g['Dm']=np.sqrt(Ri**2-reff**2)-0.3          # plan avant du module (distance à l'axe du centre sphère)
    g['gap0']=Ri-g['Dm']                        # creux optique au centre
    # carte tête : plan avant juste derrière le module
    g['Db']=g['Dm']-v['mod_t']-v['pcb_res']
    g['pcb_front']=g['Db']
    for k,(w) in (('sq',40.0),('rd',None)):
        if k=='sq': corner=np.hypot(20,20)
        else: corner=20.0
        g['pcb_'+k+'_margin']=Ri-np.sqrt(g['Db']**2+corner**2)
    g['pcb_zmin']=cz+g['Db']*np.sin(e)-20*np.cos(e)
    g['sag']=R-np.sqrt(R**2-c**2)
    return g

def geom_rg(v,g,k=2.0):
    """verre plus plat : rayon extérieur k·R passant par le bord sur la sphère (creux au centre)"""
    R=v['R']; c=g['c']; Rg=k*R; t=GLASS_T
    dc=np.sqrt(R**2-c**2)-np.sqrt(Rg**2-c**2)
    rec=(dc+Rg)-R                                # <0 : creux au centre par rapport à la sphère
    reff=abs(v['b0'])+v['mod_d']/2
    Dm=dc+np.sqrt((Rg-t)**2-reff**2)-0.3
    gap0=dc+(Rg-t)-Dm
    return dict(recess=-rec,gap0=gap0)

# ---------------------------------------------------------------- outils dessin
def shade_poly(ax, pts, color, nf, z=2, edge='#222'):
    pts=np.array(pts); poly=Polygon(pts, closed=True, transform=ax.transData, facecolor='none', edgecolor='none'); ax.add_patch(poly)
    x0,x1=pts[:,0].min(),pts[:,0].max(); z0,z1=pts[:,1].min(),pts[:,1].max()
    X,Z=np.meshgrid(np.linspace(x0,x1,500),np.linspace(z0,z1,500))
    N=nf(X,Z); L=np.array([-0.45,0.55,0.70]); L/=np.linalg.norm(L)
    d=np.clip(N[0]*L[0]+N[1]*L[1]+N[2]*L[2],0,1); s=0.42+0.62*d
    img=np.clip(np.array(to_rgb(color))[None,None,:]*s[...,None],0,1)
    im=ax.imshow(np.dstack([img,np.ones_like(d)]),extent=(x0,x1,z0,z1),origin='lower',zorder=z); im.set_clip_path(poly)
    ax.add_patch(Polygon(pts,closed=True,fill=False,edgecolor=edge,lw=0.8,zorder=z+1))
def sphn(cx,cz,R):
    def f(X,Z):
        nx=(X-cx)/R; nz=(Z-cz)/R; return (nx,nz,np.sqrt(np.clip(1-nx**2-nz**2,0,1)))
    return f
def band(cz,R,z1,z2,n=160):
    zs=np.linspace(z1,z2,n); xs=np.sqrt(np.clip(R**2-(zs-cz)**2,0,None)); return list(zip(xs,zs))+list(zip(-xs[::-1],zs[::-1]))
def newfig(npanel=2, extra_h=0.0, xspan=270.0, yspan=196.0):
    pw=xspan*S; ph=yspan*S; mx=0.15; top=0.45; bot=0.45+extra_h
    W=npanel*pw+(npanel+1)*mx; H=ph+top+bot
    fig=plt.figure(figsize=(W,H),dpi=110)
    axs=[]
    for i in range(npanel):
        ax=fig.add_axes([(mx+i*(pw+mx))/W, bot/H, pw/W, ph/H]); axs.append(ax)
    return fig,axs
def setup(ax,title,xl=(-135,135),zl=(-20,176)):
    ax.set_xlim(*xl); ax.set_ylim(*zl); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(title,fontsize=9,fontweight='bold',loc='left')
    ax.plot([xl[0]+10,xl[1]-10],[0,0],color='#999',lw=0.8,zorder=0)
TXT=[]
def T(ax,x,y,s,**kw):
    kw.setdefault('fontsize',FS); t=ax.text(x,y,s,**kw); TXT.append(t); return t
def callout(ax,target,txt,side,y,R,col='#222',dx=10):
    x=-(R+dx) if side<0 else (R+dx)
    t=ax.annotate(txt,xy=target,xytext=(x,y),fontsize=FS,color=col,ha='right' if side<0 else 'left',va='center',
        arrowprops=dict(arrowstyle='-',lw=0.6,color='#555',relpos=(1.0,0.5) if side<0 else (0.0,0.5),shrinkA=1,shrinkB=0),zorder=30)
    TXT.append(t); return t
def dim_h(ax,z,x1,x2,txt,off=2.0,col='#1c4e8a',above=True):
    ax.annotate('',xy=(x1,z),xytext=(x2,z),arrowprops=dict(arrowstyle='<->',lw=0.9,color=col),zorder=25)
    T(ax,(x1+x2)/2,z+(off if above else -off),txt,ha='center',va='bottom' if above else 'top',color=col,zorder=26)
def dim_v(ax,x,z1,z2,txt,side=1,col='#1c4e8a',tx=None):
    ax.annotate('',xy=(x,z1),xytext=(x,z2),arrowprops=dict(arrowstyle='<->',lw=0.9,color=col),zorder=25)
    T(ax,(x+side*2.0) if tx is None else tx,(z1+z2)/2,txt,ha='left' if side>0 else 'right',va='center',color=col,zorder=26)

def basis(e):
    n=np.array([np.cos(e),np.sin(e)])      # (y,z) normale de la face
    up=np.array([-np.sin(e),np.cos(e)])
    return n,up
def cap_rim(v,g,n=180):
    """points (x,y,z) du bord du verre, sur la sphère"""
    e=g['e']; R=v['R']; cz=v['cz']; al=g['alpha']
    pts=[]
    for ph in np.linspace(0,2*np.pi,n,endpoint=False):
        nn=np.array([0,np.cos(e),np.sin(e)]); rt=np.array([1,0,0]); up=np.array([0,-np.sin(e),np.cos(e)])
        d=np.cos(al)*nn+np.sin(al)*(np.cos(ph)*rt+np.sin(ph)*up)
        p=R*d; pts.append((p[0],p[1],p[2]+cz))
    return np.array(pts)
def plane_pt(v,g,dist,a,b):
    """point du plan perpendiculaire à l'axe de la face, à distance dist du centre, coordonnées locales (a droite, b haut) -> (x,y,z)"""
    e=g['e']; n=np.array([0,np.cos(e),np.sin(e)]); up=np.array([0,-np.sin(e),np.cos(e)])
    p=dist*n+b*up; return (a,p[1],p[2]+v['cz'])
def eyes(ax,cx,cz,s,k,col=WARM):
    for u in (-5.0,5.0):
        ax.add_patch(Ellipse((cx+u*s,cz),4.2*s,6.0*s*k,facecolor=col,zorder=12))

# ---------------------------------------------------------------- vue de face
def draw_face(ax,v,g,full=True):
    R=v['R']; cz=v['cz']; cut=v['cut']; gp=v['fente']; H=g['H']; e=g['e']; k=np.cos(e)
    shade_poly(ax,band(cz,R,0,cut),GRAPH,sphn(0,cz,R))
    shade_poly(ax,band(cz,R,cut+gp,H),IVOIRE,sphn(0,cz,R))
    w=np.sqrt(R**2-(cut+gp/2-cz)**2)
    ax.add_patch(Rectangle((-w,cut),2*w,gp,facecolor='#2a2620',edgecolor=WARM,lw=0.6,zorder=8))
    rim=cap_rim(v,g); ax.add_patch(Polygon(rim[:,[0,2]],closed=True,facecolor=FACE,edgecolor='#050505',lw=1.0,zorder=9))
    # reflet doux
    ax.add_patch(Ellipse((-g['c']*0.35,g['z_c']+g['c']*0.45*k),g['c']*0.7,g['c']*0.10,angle=-10,facecolor='white',alpha=0.09,lw=0,zorder=10))
    Dg=R-1.2; ra=v['act']/2; b0=v['b0']
    th=np.linspace(0,2*np.pi,160)
    pts=np.array([plane_pt(v,g,Dg,ra*np.cos(t),b0+ra*np.sin(t)) for t in th])
    ax.add_patch(Polygon(pts[:,[0,2]],closed=True,facecolor='#000',edgecolor='#2a2c31',lw=0.7,zorder=11))
    rm=v['mod_d']/2
    pm=np.array([plane_pt(v,g,Dg,rm*np.cos(t),b0+rm*np.sin(t)) for t in th])
    ax.plot(pm[:,0],pm[:,2],ls=(0,(2,2)),color='#6b6f78',lw=0.6,zorder=11)
    cs=plane_pt(v,g,Dg,0,b0); eyes(ax,0,cs[2],ra/16.2,k)
    cam=plane_pt(v,g,Dg,0,g['cam_u'])
    ax.add_patch(Ellipse((0,cam[2]),4.0,4.0*k,facecolor='#05070c',edgecolor='#3a4256',lw=0.7,zorder=12))
    ax.add_patch(Circle((-0.5,cam[2]+0.4),0.5,facecolor='#6f86b0',zorder=13))
    led=plane_pt(v,g,Dg,v['led_dx'],g['cam_u'])
    ax.add_patch(Ellipse((led[0],led[2]),1.5,1.5*k,facecolor=WARM,edgecolor='#a88',lw=0.3,zorder=12))
    ax.add_patch(Ellipse((0,H-0.8),v['btn'],2.2,facecolor=NOIR,edgecolor='#000',lw=0.5,zorder=9))
    for sx in (-1,1):
        xm=sx*v['ring']/2/np.sqrt(2); zm=cz+np.sqrt(R**2-(v['ring']/2)**2)
        ax.add_patch(Circle((xm,zm-0.6),1.4,facecolor='#d9d3c6',edgecolor='#9a948a',lw=0.5,zorder=9))
        ax.add_patch(Circle((xm,zm-0.6),0.5,facecolor='#111',zorder=10))
    nsl=5
    if 'grille' in v: z0,zs=v['grille']
    else: z0=cut*0.18; zs=cut*0.62
    for i in range(nsl):
        z=z0+i*(zs-z0)/(nsl-1)*1.0; wsl=min(26,R*0.35)
        ax.add_patch(Rectangle((-wsl,z),2*wsl,1.2,facecolor='#0b0b0c',zorder=9))
    return dict(cam=cam,led=led,cs=cs,w=w)

# ---------------------------------------------------------------- profil en coupe
def poly_polar(R,a1,a2,cz,n=80):
    th=np.linspace(a1,a2,n); return np.c_[R*np.cos(th),cz+R*np.sin(th)]
def rot_rect(ax,cy,cz_,w,h,ang,fc,ec='#222',z=6,alpha=1.0,lw=0.7,ls='-'):
    """rectangle w (suivant tangente) × h (suivant normale), centré (cy,cz_), normale à l'angle ang (rad, élévation)"""
    n=np.array([np.cos(ang),np.sin(ang)]); u=np.array([-np.sin(ang),np.cos(ang)])
    c=np.array([cy,cz_]); pts=[c+u*w/2+n*h/2,c-u*w/2+n*h/2,c-u*w/2-n*h/2,c+u*w/2-n*h/2]
    ax.add_patch(Polygon(pts,closed=True,facecolor=fc,edgecolor=ec,lw=lw,zorder=z,alpha=alpha,ls=ls))
    return pts
def draw_profile(ax,v,g):
    R=v['R']; cz=v['cz']; cut=v['cut']; gp=v['fente']; H=g['H']; Ri=g['Ri']; e=g['e']; al=g['alpha']
    hb=g['head_bottom']
    # coque en coupe : extérieur pâle, intérieur blanc
    ax.add_patch(Polygon(band(cz,R,0,cut),facecolor='#9aa0a8',edgecolor='#222',lw=0.9,zorder=1))
    ax.add_patch(Polygon(band(cz,R,hb,H),facecolor='#f3efe4',edgecolor='#222',lw=0.9,zorder=1))
    ax.add_patch(Polygon(band(cz,R,cut,hb),facecolor='#2a2620',edgecolor=WARM,lw=0.6,zorder=2))
    fl=v['floor']
    ax.add_patch(Polygon(band(cz,Ri,fl,cut),facecolor='white',edgecolor='#222',lw=0.6,zorder=2))
    ax.add_patch(Polygon(band(cz,Ri,hb,H-WALL),facecolor='white',edgecolor='#222',lw=0.6,zorder=2))
    # verre : calotte, extérieur R+0.5 (dépassement 0,5 mm)
    a1=e-al; a2=e+al; ov=0.5
    outer=poly_polar(R+ov,a1,a2,cz); inner=poly_polar(R-GLASS_T,a2,a1,cz)
    ax.add_patch(Polygon(np.vstack([outer,inner]),closed=True,facecolor=FACE,edgecolor='#000',lw=0.6,zorder=9))
    # module écran (plan, creux derrière le verre)
    n,up=basis(e); rm=v['mod_d']/2; b0=v['b0']
    cen=np.array([0,cz])+g['Dm']*n+b0*up
    pts=rot_rect(ax,cen[0]-0*n[0],cen[1],v['mod_d'],v['mod_t'],e,'#1b1c20',ec='#000',z=8)
    # recentre : rot_rect centre -> milieu de l'épaisseur
    ax.patches[-1].remove()
    cen2=cen-n*v['mod_t']/2
    rot_rect(ax,cen2[0],cen2[1],v['mod_d'],v['mod_t'],e,'#1b1c20',ec='#000',z=8)
    # zone active (trait chaud sur la face avant du module)
    p1=cen+(-v['act']/2)*up; p2=cen+(v['act']/2)*up
    ax.plot([p1[0],p2[0]],[p1[1],p2[1]],color=WARM,lw=1.6,zorder=10,solid_capstyle='butt')
    # carte tête
    pc=np.array([0,cz])+(g['Db']-4.0)*n
    rot_rect(ax,pc[0],pc[1],40.0,8.0,e,'#2f8f5b',ec='#124',z=7,alpha=0.95)
    # caméra : bloc 8×8×5 derrière la bordure
    ang_c=e+g['cam_u']/R
    ncam=np.array([np.cos(ang_c),np.sin(ang_c)])
    cc=np.array([0,cz])+(Ri-GLASS_T*0-3.2)*ncam
    rot_rect(ax,cc[0],cc[1],8.0,5.0,ang_c,'#4b5fa8',ec='#123',z=8)
    ax.add_patch(Circle(np.array([0,cz])+(R-GLASS_T+0.1)*ncam,0.0,facecolor='none'))
    # carte micros + bouton au pôle
    zt=H-WALL-1.2
    ax.add_patch(Rectangle((-v['ring']/2-3,zt-1.6),v['ring']+6,1.6,facecolor='#2f8f5b',edgecolor='#124',lw=0.5,zorder=7))
    ax.add_patch(Polygon([(-v['btn']/2,H-0.4),(0,H-0.9),(v['btn']/2,H-0.4),(v['btn']/2,H),(-v['btn']/2,H)],facecolor=NOIR,zorder=9))
    ax.add_patch(Rectangle((-3,zt-5.2),6,3.6,facecolor='#555',edgecolor='#222',lw=0.5,zorder=7))
    # base : lest, batterie, moteur, HP, USB-C
    bw,bt=v['batt']; lw_,lt=v['lest']
    ax.add_patch(Rectangle((-lw_/2,fl),lw_,lt,facecolor='#444',edgecolor='#111',lw=0.5,zorder=5))
    zb=fl+lt+0.0
    ax.add_patch(Rectangle((-bw/2,zb),bw,bt,facecolor='#e07070',edgecolor='#733',lw=0.6,zorder=6))
    zm0=zb+bt+1.0; zm1=zm0+v['motor_h']; ztip=zm1+v['motor_shaft']
    ax.add_patch(Rectangle((-14,zm0),28,v['motor_h'],facecolor='#c9a227',edgecolor='#554',lw=0.7,zorder=6))
    ax.add_patch(Rectangle((-2.5,zm1),5,v['motor_shaft'],facecolor='#bbb',edgecolor='#444',lw=0.5,zorder=6))
    zh0=ztip-6.0
    ax.add_patch(Rectangle((-8,zh0),16,hb+4.0-zh0,facecolor='#b9b9bd',edgecolor='#555',lw=0.6,zorder=6,alpha=0.9))   # moyeu de tête
    ax.add_patch(Rectangle((-26,hb),52,4.0,facecolor='#8c8c92',edgecolor='#444',lw=0.5,zorder=6))                 # plateau de tête
    # HP à l'avant
    zhp=cut*0.45; yw=np.sqrt(Ri**2-(zhp-cz)**2)
    ax.add_patch(Rectangle((yw-v['hp_t']-1,zhp-v['hp']/2),v['hp_t'],v['hp'],facecolor='#6a8fd0',edgecolor='#235',lw=0.6,zorder=6))
    ax.add_patch(Rectangle((yw-v['hp_t']-1-10,zhp-v['hp']/2+2),10,v['hp']-4,facecolor='#c5d4ee',edgecolor='#235',lw=0.5,zorder=5,ls='--'))
    zu=cut*0.5; yu=-np.sqrt(Ri**2-(zu-cz)**2)
    ax.add_patch(Rectangle((yu-0.5,zu-3),9,6,facecolor='#222',edgecolor='#000',lw=0.5,zorder=6))
    th=np.linspace(0.3,2*np.pi-0.3,60)
    ax.plot(-24+5*np.cos(th),(hb-2)+3.0*np.sin(th),color='#d33',ls='--',lw=1.0,zorder=12)
    return dict(zm0=zm0,zm1=zm1,ztip=ztip,zhp=zhp,zu=zu,yu=yu,yw=yw,zb=zb,cen=cen,pc=pc,cc=cc,zt=zt,hubtop=hb+4.0,zh0=zh0)


# ---------------------------------------------------------------- composition
XS=330.0; XL=(-165,165); ZL=(-22,178); YSP=200.0
def spread(items,gap=15.0,top=True):
    items=sorted(items,key=lambda t:-t[0]); out=[]; prev=None
    for y,tag in items:
        yy=y if prev is None else min(y,prev-gap); out.append((yy,tag)); prev=yy
    return out
def fmt(x,n=1): return (f'{x:.{n}f}').replace('.',',')

def face_panel(ax,v,g,title,dims=True):
    setup(ax,title,xl=XL,zl=ZL)
    info=draw_face(ax,v,g)
    R=v['R']; H=g['H']; cz=v['cz']; c=g['c']; cut=v['cut']; k=np.cos(g['e'])
    if dims:
        dim_h(ax,H+16,-R,R,f"Ø boule {fmt(2*R,0)}",off=1.5)
        for sx in (-1,1): ax.plot([sx*R,sx*R],[cz,H+16],color='#1c4e8a',lw=0.4,ls=':',zorder=1)
        zr=g['z_top']+4
        dim_h(ax,zr,-c,c,f"Ø verre {fmt(2*c,0)}",off=1.2)
        for sx in (-1,1): ax.plot([sx*c,sx*c],[g['z_c'],zr],color='#1c4e8a',lw=0.4,ls=':',zorder=1)
        # Ø actif dans l'écran, sous les yeux
        cs=info['cs']; ra=v['act']/2; zz=cs[2]-ra*0.55*k
        ax.annotate('',xy=(-ra*0.83,zz),xytext=(ra*0.83,zz),arrowprops=dict(arrowstyle='<->',lw=0.8,color=WARM),zorder=25)
        T(ax,0,zz-1.0,f"Ø actif {fmt(v['act'])}",ha='center',va='top',color=WARM,zorder=26)
    cam=info['cam']; led=info['led']; zm=cz+np.sqrt(R**2-(v['ring']/2)**2)
    if v.get('fallback'):
        rf=v['fallback']/2; th=np.linspace(0,2*np.pi,160)
        pf=np.array([plane_pt(v,g,R-1.2,rf*np.cos(t),v['b0']+rf*np.sin(t)) for t in th])
        ax.plot(pf[:,0],pf[:,2],color='#e0a040',lw=0.9,ls=(0,(4,2)),zorder=14)
    L=[(H-1,'btn'),(zm-4,'mic'),(g['z_c']+8,'glass'),(cam[2]+2,'cam')]
    Rr=[(cam[2]+4,'led')]+([(info['cs'][2]+12,'fb')] if v.get('fallback') else [])+[(info['cs'][2]-6,'ecr'),(cut+v['fente']/2+14,'fil'),(cut*0.45,'hp')]
    tg={'btn':((-v['btn']/2+1,H-0.8),f"bouton Ø{fmt(v['btn'],0)} au pôle"),
        'mic':((-v['ring']/2/np.sqrt(2),zm-0.6),f"4 micros, couronne Ø{fmt(v['ring'],0)}\n(trou Ø1,0, cuvette Ø3)"),
        'glass':((-c*0.98,g['z_c']),f"verre noir fumé Ø{fmt(2*c,0)}, calotte R{fmt(R,1) if R%1 else fmt(R,0)}\n(dépasse de 0,5 mm au plus)"),
        'cam':((-2.0,cam[2]),f"caméra, ouverture Ø4,0\nz = {fmt(cam[2])} (u +{fmt(g['cam_u'])} sur la face)")}
    for y,tag in spread(L,15): callout(ax,tg[tag][0],tg[tag][1],-1,y,R,dx=12)
    tr={'led':((led[0],led[2]),f"LED confidentialité Ø1,5\ndead-front, +{fmt(v['led_dx'],0)} mm de l'objectif"),
        'ecr':((v['act']/2*0.6,info['cs'][2]-v['act']/2*0.3*k),f"écran rond actif Ø{fmt(v['act'])}\nmodule {fmt(v['mod_d'],2)} (pointillé)"),
        'fb':((v['fallback']/2*0.9 if v.get('fallback') else 0,info['cs'][2]+(v['fallback']/2*0.42*k if v.get('fallback') else 0)),("repli C : AMOLED actif Ø%s\n(tireté orange, rapport %s)"%(fmt(v['fallback']),fmt(v['fallback']/(2*R),2)) if v.get('fallback') else 'x')),
        'fil':((info['w'],cut+v['fente']/2),"filet noir fumé = voyant d'état\n(fixe, base)"),
        'hp':((min(26,R*0.35),cut*0.45),"grille HP (1 HP Ø28, base)")}
    for y,tag in spread(Rr,15): callout(ax,tr[tag][0],tr[tag][1],1,y,R,dx=12)

def profile_panel(ax,v,g,title):
    setup(ax,title,xl=XL,zl=ZL)
    info=draw_profile(ax,v,g)
    R=v['R']; H=g['H']; cz=v['cz']; cut=v['cut']; hb=g['head_bottom']; e=g['e']; Ri=g['Ri']
    n,up=basis(e)
    # cotes verticales à droite
    xd=R+6
    dim_v(ax,xd,0,H,f"H {fmt(H,1) if H%1 else fmt(H,0)}",side=1)
    dim_v(ax,xd+9,0,cut,f"base {fmt(cut,1) if cut%1 else fmt(cut,0)}",side=1)
    dim_v(ax,xd+18,hb,g['z_bot'],f"marge {fmt(g['marge'])}",side=1)
    for t in ax.texts[-3:]: t.set_rotation(90); t.set_ha('left'); t.set_va('center')
    # axe face
    p0=np.array([0,cz]); pe=p0+(R+3)*n; ax.plot([p0[0],pe[0]],[p0[1],pe[1]],color='#c33',lw=0.7,ls='-.',zorder=15)
    ax.plot([0,R*0.55],[cz,cz],color='#c33',lw=0.5,ls=':',zorder=15)
    T(ax,0.60*(R+3)*n[0]-3,cz+0.60*(R+3)*n[1]+2,f"axe de la face +{fmt(v['elev'],0)}°",color='#c33',ha='right',va='bottom',rotation=0,zorder=16)
    # étiquettes droite (avant)
    gp=np.array([0,cz])+(R+0.5)*np.array([np.cos(e+g['alpha']*0.55),np.sin(e+g['alpha']*0.55)])
    mc=info['cen']; pc=info['pc']
    Rr=[(g['z_top']+4,'glass'),(mc[1]+8,'mod'),(pc[1]-4,'pcb'),(info['cc'][1]+2,'cam'),(info['zhp'],'hp')]
    tr={'glass':(gp,f"verre Ø{fmt(2*g['c'],0)} en calotte sphérique\nexterieur R+0,5, épaisseur {fmt(GLASS_T)}".replace('exterieur','extérieur')),
        'mod':(tuple(mc+up*0.2),f"module écran plat, épaisseur {fmt(v['mod_t'])}\ncreux optique au centre {fmt(g['gap0'])} mm"),
        'pcb':(tuple(pc+up*14),f"carte principale tête 40×40×8\n(ESP32-S3, caméra, ampli, micros)"),
        'cam':(tuple(info['cc']),"module caméra ≈8×8×5 (HYP)\nderrière la bordure"),
        'hp':((info['yw']-3,info['zhp']),f"HP Ø28 + volume arrière ≈10 mm")}
    for y,tag in spread(Rr,17): callout(ax,tr[tag][0],tr[tag][1],1,y,R,dx=34)
    zb=info['zb']; ztip=info['ztip']
    Ll=[(H-3,'mic'),(info['hubtop']+6,'hub'),(info['zm1']+4,'mot'),(zb+v['batt'][1]+3,'bat'),(v['floor']+3,'lest'),(info['zu']+14,'usb'),(hb-8,'boucle')]
    tl={'mic':((-v['ring']/2-2,info['zt']-1),"carte micros + bouton\n(flex vers la carte tête)"),
        'hub':((-8,info['zh0']+7),f"moyeu de tête + plateau\n(bout d'arbre z {fmt(ztip)})"),
        'mot':((-14,info['zm0']+v['motor_h']*0.5),f"pas-à-pas 28BYJ-48 Ø28×{fmt(v['motor_h'],0)}\n(arbre {fmt(v['motor_shaft'])})"),
        'bat':((-v['batt'][0]/2,zb+v['batt'][1]/2),v['batt_txt'].replace(' (Adafruit 328, BOM)','\n(Adafruit 328, BOM)') if v['R']>70 else v['batt_txt'].replace(' ≈','\n≈')),
        'lest':((-v['lest'][0]/2,v['floor']+v['lest'][1]/2),f"lest acier Ø{fmt(v['lest'][0],0)}×{fmt(v['lest'][1])}"),
        'usb':((info['yu']+4,info['zu']),"USB-C (arrière)"),
        'boucle':((-24-5,hb-2),"boucle de service pivot\n8–10 conducteurs")}
    for y,tag in spread(Ll,15): callout(ax,tl[tag][0],tl[tag][1],-1,y,R,dx=16)

def save_variant(v,g,path,sub):
    fig,axs=newfig(2,extra_h=0.05,xspan=XS,yspan=YSP)
    face_panel(axs[0],v,g,f"{v['name']} — vue de face")
    profile_panel(axs[1],v,g,f"{v['name']} — profil en coupe médiane (avant → droite)")
    fig.text(0.006,0.012,sub,fontsize=7.5,color='#444',va='bottom')
    fig.canvas.draw(); bad=overlaps(fig)
    fig.savefig(path,facecolor='white'); plt.close(fig); return bad

def overlaps(fig):
    r=fig.canvas.get_renderer(); bb=[]
    for t in TXT:
        if not t.get_text().strip() or not t.get_visible(): continue
        try: b=matplotlib.text.Text.get_window_extent(t,r)
        except Exception: continue
        bb.append((t,b))
    bad=[]
    for i in range(len(bb)):
        for j in range(i+1,len(bb)):
            if bb[i][1].overlaps(bb[j][1]): bad.append((bb[i][0].get_text()[:30],bb[j][0].get_text()[:30]))
    small=[t.get_text()[:20] for t,_ in bb if t.get_fontsize()<7]
    TXT.clear(); return bad+[('police<7',s) for s in small]


def fb_fix():
    pass

# ---------------------------------------------------------------- comparatif
def comparatif(path,gs):
    fig,axs=newfig(3,extra_h=0.0,xspan=200.0,yspan=236.0)
    items=[('Concept A (réf. figée)',A,gs['A']),('V1 — Ø150, écran D 2,1"',V1,gs['V1']),('V2 — Ø115, écran C AMOLED 1,75"',V2,gs['V2'])]
    ra=A['act']/150.0
    for ax,(t,v,g) in zip(axs,items):
        ax.set_xlim(-100,100); ax.set_ylim(-86,150); ax.set_aspect('equal'); ax.axis('off')
        ax.set_title(t,fontsize=9,fontweight='bold',loc='left')
        ax.plot([-92,92],[0,0],color='#999',lw=0.8,zorder=0)
        info=draw_face(ax,v,g)
        R=v['R']; H=g['H']
        dim_h(ax,H+9,-R,R,f"Ø boule {fmt(2*R,0)}",off=1.2)
        zr=g['z_top']+4 if v is not V2 else g['z_top']+4
        cs=info['cs']; rr=v['act']/2; zz=cs[2]-rr*0.55*np.cos(g['e'])
        ax.annotate('',xy=(-rr*0.83,zz),xytext=(rr*0.83,zz),arrowprops=dict(arrowstyle='<->',lw=0.8,color=WARM),zorder=25)
        T(ax,0,zz-1.0,f"Ø {fmt(v['act'])}",ha='center',va='top',color=WARM,zorder=26)
        surf=g['ratio_s']*100
        lines=[f"Ø boule {fmt(2*R,0)} · Ø verre {fmt(2*g['c'],0)} · Ø actif {fmt(v['act'])}",
               f"écran : {v['screen']}",
               f"rapport Ø actif / Ø boule : {fmt(g['ratio_d'],3)}  (×{fmt(g['ratio_d']/ra,2)} vs A)",
               f"surface écran / silhouette de face : {fmt(surf,1)} %  (×{fmt(g['ratio_s']/ra**2,2)} vs A)",
               f"Ø verre / Ø boule : {fmt(g['glass_ratio']*2/2,2)}",
               f"face inclinée +{fmt(v['elev'],0)}° · caméra z {fmt(info['cam'][2])}",
               f"marge bord du verre → fente : {fmt(g['marge'])} mm" if v is not A else f"marge bord du verre → fente : {fmt(g['marge'])} mm (verre Ø50 plat)"]
        T(ax,-98,-14,'\n'.join(lines),ha='left',va='top',fontsize=FS,color='#222',linespacing=1.5)
    fig.text(0.006,0.008,"Même échelle pour les trois vues (1 mm = 0,0335 in). Verre dessiné en calotte sur la sphère (dépassement 0,5 mm). Pointillé = contour du module derrière le verre. HYP à confirmer par @cad / @spark / @parts.",fontsize=7.5,color='#444')
    fig.canvas.draw(); bad=overlaps(fig); fig.savefig(path,facecolor='white'); plt.close(fig); return bad


def stack(v,g):
    fl=v['floor']; bw,bt=v['batt']; lw_,lt=v['lest']
    zb=fl+lt; zm0=zb+bt+1.0; zm1=zm0+v['motor_h']; tip=zm1+v['motor_shaft']
    return dict(zm0=zm0,zm1=zm1,tip=tip,over=tip-v['cut'])
def equator_tilt(v,g):
    R=v['R']; cz=v['cz']; hb=cz+v['fente']
    need=hb+3.0
    return np.degrees(g['alpha']+np.arcsin((need-cz)/R))
def mod_bottom_z(v,g):
    e=g['e']; return v['cz']+g['Dm']*np.sin(e)+(v['b0']-v['mod_d']/2)*np.cos(e)
def fps(w,h,mhz,lanes,bpp=16):
    bits=w*h*bpp; return bits/(mhz*1e6*lanes)*1000

MODS=[
 ('ref','1,28" BuyDisplay ER-TFT1.28-3 (référence BOM)',32.4,'35,59 × 37,74 × 1,6 (nappe repliée)','240×240','GC9A01','SPI 4 fils','BOM @parts (bom_notes.md) ; fiche Waveshare 1.28inch LCD Module : https://www.waveshare.net/shop/1.28inch-LCD-Module.htm (Ø actif 32,4, module Ø37,5)','Adafruit 6178 : 17,50 USD (https://www.adafruit.com/product/6178)','lu par forma (Waveshare, Adafruit)'),
 ('A','A. BuyDisplay ER-TFT016-2, 1,6" IPS',39.84,'42,94 × 45,89 × 2,0','400×400','ST77903','QSPI','https://www.buydisplay.com/qspi-1-6-inch-400x400-round-circle-screen-ips-tft-display-panel-st77903','7,16 USD, en stock','@parts (bom_notes.md), non relu par forma ; GRAM interne à confirmer (@spark)'),
 ('B','B. Waveshare 1.85inch Touch LCD Module',45.68,'55 × 55 sur PCB ; épaisseur non trouvée','360×360','ST77916 + CST816S (tactile I2C)','QSPI','https://www.waveshare.com/1.85inch-touch-lcd-module.htm','≈17,3–17,6 USD ; stock non lu','@parts (bom_notes.md), non relu par forma'),
 ('C','C. Viewe ALL-UEOL018VG-RA31-A001A, AMOLED 1,75"',43.76,'45,93 × 46,35 × 0,8 (dalle) ; nappe non trouvée','466×466','CO5300 + CST9217 (tactile)','QSPI (la fiche annonce aussi MIPI : commander la version QSPI)','https://viewedisplay.com/product/1-75-inch-466x466-round-amoled-display-with-touch-screen/','14,99 USD ; stock non affiché','@parts (bom_notes.md), non relu par forma'),
 ("C2","C'. NoseDisplay ND018AMC466466-B02, AMOLED 1,75\" (variante de C)",43.76,'48,15 × 47,10 × 2,57 (avec verre)','466×466','CO5300 + CST9217','QSPI (la A02 est en MIPI : commander la B02)','https://www.nosedisplay.com/products/amoled-1-75-inch-round-display-466x466-resolution-700nits-qspi-interface/','échantillon 15,60 USD','lu par forma (page produit)'),
 ('D','D. iFuture GC9B72 2,1"',53.34,'≈ Ø56,0 × 2,5 (cotes ≈ vendeur)','360×360','GC9B72','SPI 4 fils','https://ifuturetech.org/product/gc9b72-10p-360x360-spi-2-1-inch-round-display-module/','599 INR ≈ 6,48 USD ; stock non confirmé','@parts (bom_notes.md) ; pas de datasheet, cotes approximatives'),
 ('E','E. DisplayModule DMKDI0180F5NA, 1,8"',45.68,'48,08 × 49,95 × 1,94','360×360','ST77916','SPI / QSPI / MCU 8 bits','https://www.displaymodule.com/products/1-8inch-round-tft-lcd-360x360-dmkdi0180f5na','19,00 USD (prix soldé)','lu par forma (page produit)'),
 ('F','F. TDO TS021WVC02NP-B1323B, 2,1" (carte d\'adaptation)',53.28,'56,18 × 59,71 ; épaisseur à lire sur le plan p.16','480×480','TR230S','QSPI ou SPI 4 fils','https://www.panelook.com/upload/product/89418/202511195625.pdf','prix non trouvé (liste similaire 10,45–14,26 USD sur china-lcdmodule.com, même référence non confirmée)','lu par forma (fiche PDF). Pilote TR230S non vérifié, à contrôler par @spark'),
 ('G','G. BuyDisplay / EastRising ER-TFT021-2-6318, 2,1"',53.28,'59,26 × 61,27 (visible Ø52,88)','480×480','LT7683 (pont graphique)','SPI 3 ou 4 fils','https://www.buydisplay.com/round-2-1-inch-480x480-tft-module-w-capacitive-touch-spi-i2c-opt-for-arduino-shield','36,13 USD','lu par forma (page produit)'),
]
EXCL=[
 ('2,1" 480×480 ST7701S, Waveshare ESP32-S3-Touch-LCD-2.1 / Adafruit 5792 (39,95 USD)','RGB parallèle 16 bits + SPI de configuration : interdit (incompatible avec la caméra sur ESP32-S3)'),
 ('2,8" 480×480 ST7701, Waveshare ESP32-S3-Touch-LCD-2.8C','RGB parallèle : interdit. Aucun rond de 2,8" en SPI/QSPI trouvé'),
 ('1,6" 400×400 ST7797, Winstar (Ø actif 39,84 ; 42,94 × 45,89 × 1,94)','MIPI DSI : l\'ESP32-S3 n\'a pas de port DSI. Le 1,6" QSPI équivalent est l\'option A'),
]

def write_md(gs,path):
    g1,g2,gA=gs['V1'],gs['V2'],gs['A']
    s1,s2=stack(V1,g1),stack(V2,g2)
    rgv1=geom_rg(V1,g1,2.0); rgv2=geom_rg(V2,g2,2.0)
    eA=gA['e']; zc=gA['z_c']; ce=np.cos(eA)
    figed_bot=zc+(A['b0']-17.8)*ce
    def cadcase(gap):
        top=-(2.0+gap); cen=top-16.2; return zc+(cen-17.8)*ce
    L=[]
    P=L.append
    P("# orbe — G1b : variantes de face avant (écran plus grand)")
    P("")
    P("**Statut : propositions à arbitrer par Mathieu** (le choix final lui revient). La spec figée specs/industrial-design.md n'est pas modifiée : ce fichier est une étude parallèle.  ")
    P("Rendus : [g1b-v1.png](g1b-v1.png) · [g1b-v2.png](g1b-v2.png) · [g1b-comparatif.png](g1b-comparatif.png) · script _gen_g1b.py. Cotes en mm, rendus à la même échelle. HYP = hypothèse. Contraintes de @spark : carte principale dans la tête, 8 à 10 conducteurs dans le pivot, écran QSPI ou SPI uniquement (pas de RGB).  ")
    P("Rien de l'ancien projet Sphère Ø70 mm n'est utilisé.")
    P("")
    P("## 1. Les deux variantes")
    P("")
    P("| | Concept A (référence figée) | **V1** — même boule Ø150 | **V2** — boule Ø115 |")
    P("|---|---|---|---|")
    P("| Module écran | 1,28\" GC9A01, SPI (réf. BOM) | **D** iFuture GC9B72 2,1\", SPI 4 fils ; repli premium **C** | **C** Viewe AMOLED 1,75\" CO5300, QSPI |")
    P(f"| Ø actif écran | {fmt(A['act'])} | **{fmt(V1['act'])}** (repli C : 43,8) | **{fmt(V2['act'])}** |")
    P(f"| **Rapport Ø actif / Ø boule** | {fmt(gA['ratio_d'],3)} | **{fmt(g1['ratio_d'],3)}** (×{fmt(g1['ratio_d']/gA['ratio_d'],2)}) ; repli C : {fmt(43.76/150,3)} | **{fmt(g2['ratio_d'],3)}** (×{fmt(g2['ratio_d']/gA['ratio_d'],2)}) |")
    P(f"| Rapport des surfaces vues de face (écran / silhouette) | {fmt(gA['ratio_s']*100,1)} % | **{fmt(g1['ratio_s']*100,1)} %** (×{fmt(g1['ratio_s']/gA['ratio_s'],1)}) ; repli C : {fmt((43.76/150)**2*100,1)} % | **{fmt(g2['ratio_s']*100,1)} %** (×{fmt(g2['ratio_s']/gA['ratio_s'],1)}) |")
    P("| Ø boule / centre de la sphère / H | 150 / z 60 / 135 | 150 / z 60 / 135 | 115 / z 46 / 103,5 |")
    P("| Plat de pose, base, fente, tête | Ø90, 48, 1,6, 85 | Ø90, 48, 1,6, 85 | Ø69, 36,8, 1,2, 65,5 (homothétie ×0,767 ; fente ramenée à 1,2) |")
    P("| Bouton, couronne micros | Ø14, Ø40 | Ø14, Ø40 | Ø11, Ø30 (trous Ø1,0 et cuvettes Ø3 inchangés : acoustique) |")
    P(f"| Verre noir fumé | Ø50 plat, +20° | **Ø{fmt(2*g1['c'],0)} en calotte R75**, inclinaison +{fmt(V1['elev'],0)}° | **Ø{fmt(2*g2['c'],0)} en calotte R57,5**, inclinaison +{fmt(V2['elev'],0)}° |")
    P(f"| Rapport Ø verre / Ø boule | {fmt(gA['glass_ratio'],2)} | {fmt(g1['glass_ratio'],2)} | {fmt(g2['glass_ratio'],2)} |")
    P(f"| Centre du verre (z) ; bas du verre (z) | {fmt(gA['z_c'])} ; {fmt(gA['z_bot'])} | {fmt(g1['z_c'])} ; {fmt(g1['z_bot'])} | {fmt(g2['z_c'])} ; {fmt(g2['z_bot'])} |")
    P(f"| **Marge bord du verre → haut de la fente** (3 mm minimum) | {fmt(gA['marge'])} | **{fmt(g1['marge'])}** | **{fmt(g2['marge'])}** |")
    P(f"| Caméra Ø4 : position sur la face ; z | +20 ; 107 (spec figée) | +{fmt(g1['cam_u'])} ; z {fmt(gs['V1c'][2])} : dans la bordure noire, {fmt(g1['lens_clear_act'])} mm jusqu'à l'écran actif, {fmt(g1['lens_clear_rim'])} mm jusqu'au bord du verre | +{fmt(g2['cam_u'])} ; z {fmt(gs['V2c'][2])} : {fmt(g2['lens_clear_act'])} mm jusqu'à l'écran, {fmt(g2['lens_clear_rim'])} mm jusqu'au bord du verre |")
    P(f"| LED de confidentialité Ø1,5 | 4,2 mm de l'objectif | {fmt(V1['led_dx'],0)} mm à droite, même ligne | {fmt(V2['led_dx'],0)} mm à droite, même ligne |")
    P(f"| Coupe à z 48 (36,8 en V2) | oui | **oui**, marge {fmt(g1['marge'])} mm | **oui**, marge {fmt(g2['marge'])} mm |")
    P(f"| Repli équateur (base 60 en V1 ; 46 en V2) | n/a | possible seulement si la face monte à **+{fmt(equator_tilt(V1,g1),0)}°** (verre trop bas sinon) : à éviter | possible seulement à **+{fmt(equator_tilt(V2,g2),0)}°** : à éviter |")
    P("")
    P("Le verre est dessiné comme un arc qui suit la sphère : face extérieure à R+0,5 (dépassement 0,5 mm, limite 1 mm). Le module écran, lui, est plat : voir le creux optique au §4.")
    P("")
    P("### Point signalé par @cad (bas de l'écran à ≈ 2 mm de la coupe z 48)")
    P(f"Vérifié dans ma géométrie. Dans la spec figée (caméra à +20 sur la face, z ≈ 107, écran en dessous), le bas du module Ø35,6 est à z ≈ {fmt(figed_bot)}, soit {fmt(figed_bot-48)} mm au-dessus de z 48 : pas de conflit. Le chiffre de @cad se retrouve si la caméra descend au centre de la face (z ≈ 88) avec l'écran dessous : bas du module à z ≈ {fmt(cadcase(7.0))} (écart objectif → écran 7 mm) ou {fmt(cadcase(5.0))} (5 mm), soit 0 à 2 mm de z 48. Cette disposition est donc à proscrire. Dans V1 et V2 la caméra passe au-dessus de l'écran, dans la bordure : bas du module à z {fmt(mod_bottom_z(V1,g1))} (V1) et z {fmt(mod_bottom_z(V2,g2))} (V2), soit {fmt(mod_bottom_z(V1,g1)-g1['head_bottom'])} et {fmt(mod_bottom_z(V2,g2)-g2['head_bottom'])} mm au-dessus du haut de la fente.")
    P("")
    P("## 2. Écrans ronds réels (QSPI ou SPI uniquement)")
    P("")
    P("Ordre : liste de @parts (A à D, bom_notes.md), puis écrans que j'ai lus moi-même (E à G). **Tout est à confirmer par @parts** ; prix et stocks relevés le 12/12/2026. Rapport = Ø actif / Ø boule.")
    P("")
    P("| Réf. | Ø actif | Module (mm) | Résolution | Contrôleur | Interface | Rapport sur Ø150 | Rapport sur Ø115 | Prix | Source |")
    P("|---|---|---|---|---|---|---|---|---|---|")
    for key,name,act,mod,res,ctl,itf,src,price,stat in MODS:
        P(f"| {name} | {fmt(act,2) if round(act*100)%10 else fmt(act,1)} | {mod} | {res} | {ctl} | {itf} | {fmt(act/150,3)} | {fmt(act/115,3)} | {price} | {src} — *{stat}* |")
    P("")
    P("Écartés (interface) :")
    for a,b in EXCL: P(f"- {a} : {b}.")
    P("")
    P("Aucun rond AMOLED de 2,1\" en QSPI/SPI trouvé ; le plus grand rond SPI/QSPI est le 2,1\" LCD (D, F, G), le plus grand AMOLED est le 1,75\" (C). Aucun 2,8\" en SPI/QSPI.")
    P("")
    P("**Ce que l'interface implique sur ESP32-S3** (images RGB565 pleine trame, bus à 40 MHz, protocole non compté) :")
    P(f"- 240×240 SPI : 115 kB, ≈ {fmt(fps(240,240,40,1),0)} ms par image ; 360×360 SPI 1 bit (D) : 259 kB, ≈ {fmt(fps(360,360,40,1),0)} ms, soit ≈ {fmt(1000/fps(360,360,40,1),0)} images/s en pleine trame (suffisant pour des yeux animés en mise à jour partielle) ;")
    P(f"- QSPI à 40 MHz : 360×360 (B, E) ≈ {fmt(fps(360,360,40,4),0)} ms ; 400×400 (A) ≈ {fmt(fps(400,400,40,4),0)} ms ; 466×466 AMOLED (C) ≈ {fmt(fps(466,466,40,4),0)} ms ; 480×480 (F) ≈ {fmt(fps(480,480,40,4),0)} ms ;")
    P("- le tampon pleine trame (434 kB pour C) va en PSRAM 8 Mo ; le DMA demande des tampons partiels en SRAM interne. Le ST77903 (A) n'aurait pas de RAM graphique : rafraîchissement continu par le MCU, à confirmer par @spark ;")
    P("- GPIO : SPI 6 ; QSPI 6 à 7 (pas de rétroéclairage sur l'AMOLED) ; tactile I2C +2 à 4. Le tactile n'est pas prévu dans la spec d'orbe : prendre la version sans tactile si elle existe.")
    P("")
    P("**LCD ou AMOLED derrière du verre fumé.** Un LCD rétroéclairé (D) garde un fond gris sombre allumé : sous un verre à 25 % de transmission (HYP de rendu), le cadre de l'écran peut rester visible et l'écran « éteint » ne disparaît pas complètement. L'AMOLED (C) est vraiment noir : il disparaît et seuls les yeux flottent. C'est le meilleur argument visuel pour C.")
    P("Finesse : D donne 360 px sur Ø53,3 (pas 0,148 mm, ≈ 172 ppi) ; C donne 466 px sur Ø43,8 (pas 0,094 mm, ≈ 270 ppi).")
    P("")
    P("## 3. Encombrement (calcul dans _gen_g1b.py, coque 2,5 mm HYP)")
    P("")
    P("**Carte principale dans la tête** (spark : ≈ 40×40×8 avec composants), dans un plan parallèle à la face, derrière le module écran. Marge = distance entre le coin le plus éloigné de la carte et la paroi intérieure de la tête.")
    P("")
    P("| | V1 | V2 |")
    P("|---|---|---|")
    P(f"| Empilement derrière le verre | verre {fmt(GLASS_T)} + creux {fmt(g1['gap0'])} + module {fmt(V1['mod_t'])} + réserve {fmt(V1['pcb_res'])} | verre {fmt(GLASS_T)} + creux {fmt(g2['gap0'])} + module {fmt(V2['mod_t'])} + réserve {fmt(V2['pcb_res'])} |")
    P(f"| Marge, carte **carrée** 40×40 | **{fmt(g1['pcb_sq_margin'])} mm** | **{fmt(g2['pcb_sq_margin'])} mm** |")
    P(f"| Marge, carte **ronde** Ø40 (ou carrée à coins coupés) | {fmt(g1['pcb_rd_margin'])} mm | {fmt(g2['pcb_rd_margin'])} mm |")
    P(f"| Bas de la carte (z) ; haut de la fente (z) | {fmt(g1['pcb_zmin'])} ; {fmt(g1['head_bottom'])} | {fmt(g2['pcb_zmin'])} ; {fmt(g2['head_bottom'])} |")
    P("| Verdict | tient, large | tient en limite avec une carte carrée (marge sous 3 mm) : prévoir une carte ronde Ø40 ou à coins coupés |")
    P("")
    P("Autres éléments de la tête : module caméra ≈ 8×8×5 derrière la bordure (il ne doit pas chevaucher le contour du module écran : le haut du module est à 1 à 3 mm de l'objectif, à vérifier par @cad) ; carte micros + bouton au pôle, reliée à la carte principale par un flex ; antenne de l'ESP32-S3 à dégager de tout métal (cadre du module écran), position de la carte à régler avec @spark.")
    P("")
    P("**Base : pas-à-pas, batterie, HP, USB-C.**")
    P("")
    P("| | V1 (base 48) | V2 (base 36,8) |")
    P("|---|---|---|")
    P(f"| Pas-à-pas | 28BYJ-48 : corps Ø28 × {fmt(V1['motor_h'],0)}, arbre Ø5 sur ≈ {fmt(V1['motor_shaft'])}, pattes à 35 mm (HYP). Alternative NEMA 8 : 20×20, corps 28 à 38 mm, trop long pour V2. | idem |")
    P(f"| Batterie | {V1['batt_txt']} | {V2['batt_txt']} : capacité divisée par 2 environ |")
    P(f"| Lest acier | Ø{fmt(V1['lest'][0],0)} × {fmt(V1['lest'][1])} ≈ 100 g | Ø{fmt(V2['lest'][0],0)} × {fmt(V2['lest'][1])} ≈ 50 g |")
    P(f"| Empilement : moteur z → bout d'arbre z | {fmt(s1['zm0'])} → {fmt(s1['tip'])} | {fmt(s2['zm0'])} → {fmt(s2['tip'])} |")
    P(f"| Bout d'arbre vs fente (z {fmt(V1['cut'],0)} / {fmt(V2['cut'])}) | **{fmt(-s1['over'])} mm de marge** | **dépasse de {fmt(s2['over'])} mm** : le moyeu de la tête descend dans la base (manchon), faisable mais à dessiner |")
    P("| HP Ø28 × 5 + volume arrière ≈ 10, devant le moteur | tient | tient, plus serré |")
    P("| Roulement de pivot 6806-2RS Ø42, alésage Ø30 (BOM MECH-01) | tient | tient, mais n'est plus concentrique avec le moteur Ø28 : arbre central ou moteur décalé avec courroie, à trancher par @cad |")
    P("")
    P(f"Si V2 ne tient pas en base 36,8 : la coupe à l'équateur (base 46) donne l'air manquant, mais impose une face à +{fmt(equator_tilt(V2,g2),0)}° (trop cabrée) ou un verre plus petit. L'autre sortie est Ø120 (rapport 0,365 avec C, base 38,4, soit +1,6 mm).")
    P("")
    P("## 4. Risques")
    P("")
    P(f"- **Creux optique (V1 et V2)** : le module est plat, le verre est une calotte. Pour que le bord du module ne touche pas le verre, le centre de l'écran est à **{fmt(g1['gap0'])} mm** (V1) et **{fmt(g2['gap0'])} mm** (V2) derrière le verre. Les yeux flottent derrière une bulle et la parallaxe se voit de côté. Remèdes : verre moins bombé (rayon 2R : creux {fmt(rgv1['gap0'])} / {fmt(rgv2['gap0'])} mm, mais la face est alors creusée de {fmt(rgv1['recess'])} / {fmt(rgv2['recess'])} mm sous la sphère au centre) ou collage optique par résine (à tester). **À valider en premier par un prototype imprimé avec son verre.**")
    P("- **V1, écran D** : aucune datasheet, cotes « ≈ » du vendeur, stock non confirmé, contrôleur GC9B72 peu documenté (pilote ESP-IDF à vérifier). LCD : fond non noir derrière le verre fumé. Repli : C (rapport 0,29, soit ×1,35 par rapport à A).")
    P("- **V2, écran C** : épaisseur 0,8 = dalle nue (la version Nose avec verre fait 2,57) ; nappe non cotée ; version QSPI à commander. Autonomie divisée par 2 environ : à chiffrer par @spark. AMOLED : risque de marquage sur des yeux fixes, prévoir un léger mouvement.")
    P("- **V2, fabrication** : coque Ø115 à parois fines, moins de place autour du moteur ; le verre Ø56 sur R57,5 est plus galbé (flèche 7,3 mm contre 8,2 pour V1 avec Ø68).")
    P("- **Face en verre** : calotte à fabriquer (PMMA thermoformé ou usiné), plus cher qu'un disque plat.")
    P("")
    P("## 5. Recommandation")
    P("")
    P(f"Je recommande **V2** (Ø115 avec C, AMOLED 1,75\"). Rapport écran/boule {fmt(g2['ratio_d'],2)} contre {fmt(g1['ratio_d'],2)} pour V1 (surface vue de face ×{fmt(g2['ratio_s']/g1['ratio_s'],2)}), noir parfait derrière le verre fumé, 466 px, QSPI. V1 ne se justifie que si Mathieu tient à la boule Ø150 : D donne le plus grand écran (Ø53,3) mais sans datasheet et en LCD, et il n'apporte que ×{fmt(g1['ratio_d']/gA['ratio_d'],2)} le rapport de A contre ×{fmt(g2['ratio_d']/gA['ratio_d'],2)} pour V2, sur une boule dont le volume est {fmt((115/150)**3,2)} fois celui de V1. Le point dur de V2 est la base de 36,8 (arbre qui entre dans la fente, batterie ≈ 1000 mAh) : si @cad ne tient pas, passer à Ø120 plutôt que remonter la coupe. **Choix final : Mathieu**, après validation des modules par @parts, de l'interface par @spark et de l'empilement par @cad.")
    P("")
    P("## 6. À confirmer")
    P("- @parts : cotes réelles des modules retenus (épaisseur et nappe de C, datasheet de D), version QSPI de C, avec ou sans tactile, prix et stock.")
    P("- @spark : pilote ESP-IDF pour GC9B72 (D) et CO5300 (C), GPIO, antenne et carte ronde Ø40, autonomie avec ≈ 1000 mAh en V2.")
    P("- @cad : creux optique et forme du verre (calotte ou plus plat), moyeu qui descend dans la base en V2, chevauchement module caméra / module écran, roulement et moteur.")
    open(path,'w',encoding='utf-8').write('\n'.join(L)+'\n')

if __name__=='__main__':
    gs={k:geom(v) for k,v in (('A',A),('V1',V1),('V2',V2))}
    sub="Cotes en mm, même échelle pour V1 et V2 (1 mm = 0,0335 in). HYP = hypothèse, à confirmer par @cad / @spark / @parts. Croquis conceptuel, pas une CAO. Pointillé = contour du module écran derrière le verre."
    print('overlaps V1',save_variant(V1,gs['V1'],D+'g1b-v1.png',sub))
    print('overlaps V2',save_variant(V2,gs['V2'],D+'g1b-v2.png',sub))
    print('overlaps comparatif',comparatif(D+'g1b-comparatif.png',gs))
    for key,v in (('V1c',V1),('V2c',V2)):
        gs[key]=plane_pt(v,gs[key[:2]],v['R']-1.2,0,gs[key[:2]]['cam_u'])
    write_md(gs,D+'g1b-variantes.md')
    print('md ok')
