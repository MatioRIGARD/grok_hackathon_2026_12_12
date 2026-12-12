# -*- coding: utf-8 -*-
"""orbe — concept V2 figé (G1b) : face, profil coté, coupe schématique, vue de dessus -> concept-v2-final.png.
Réutilise la géométrie de _gen_g1b.py (V2)."""
import sys
sys.path.insert(0,'/workspace/projects/orbe/design')
import numpy as np
import _gen_g1b as G
from _gen_g1b import (V2,geom,draw_face,face_panel,callout,spread,fmt,T,TXT,overlaps,shade_poly,sphn,band,poly_polar,rot_rect,basis,cap_rim,
                      plane_pt,dim_h,dim_v,setup,GLASS_T,WALL,IVOIRE,GRAPH,NOIR,FACE,WARM,FS,stack,Polygon,Rectangle,Circle,Ellipse,plt,D)
S2=0.0235
AMBER='#FFB000'
v=dict(V2)
v.update(act=43.76,grille=(15.0,29.8),mod_d=47.10,mod_t=2.57,b0=-3.35,screen='NoseDisplay ND018AMC466466-B02')
MOD_W,MOD_H=47.10,48.15      # module 48,15 × 47,10 : 48,15 vertical (le long de la face), HYP orientation
g=geom(v);
# creux optique et plan du module : le point le plus éloigné est un coin du module rectangulaire
_rfar=max(np.hypot(MOD_W/2,v['b0']+MOD_H/2),np.hypot(MOD_W/2,v['b0']-MOD_H/2))
g['Dm']=np.sqrt(g['Ri']**2-_rfar**2)-0.3
g['gap0']=g['Ri']-g['Dm']
g['Db']=g['Dm']-v['mod_t']-v['pcb_res']
g['pcb_rd_margin']=g['Ri']-np.sqrt(g['Db']**2+20**2)
R=v['R']; cz=v['cz']; cut=v['cut']; gp=v['fente']; H=g['H']; hb=g['head_bottom']; Ri=g['Ri']; e=g['e']; al=g['alpha']
st=stack(v,g)

def fix_face(ax):
    """remplace le contour pointillé circulaire du module par le rectangle 47,10 × 48,15 projeté, et passe la LED de confidentialité en ambre"""
    from matplotlib.lines import Line2D
    for ln in list(ax.lines):
        if ln.get_linestyle() not in ('-','solid') and ln.get_color() in ('#6b6f78',):
            ln.remove()
    Dg=R-1.2; b0=v['b0']
    hw,hh=MOD_W/2,MOD_H/2
    corners=[(-hw,b0-hh),(hw,b0-hh),(hw,b0+hh),(-hw,b0+hh),(-hw,b0-hh)]
    pts=[plane_pt(v,g,Dg,a,b) for a,b in corners]
    ax.plot([q[0] for q in pts],[q[2] for q in pts],ls=(0,(2,2)),color='#6b6f78',lw=0.6,zorder=11)
    for pch in ax.patches:
        if isinstance(pch,Ellipse) and pch.get_facecolor()[:3]==tuple(__import__('matplotlib').colors.to_rgb(WARM)) and abs(pch.get_width()-1.5)<0.01:
            pch.set_facecolor(AMBER); pch.set_edgecolor('#a06000')
    for t in ax.texts:
        if t.get_text().startswith('écran rond actif'):
            t.set_text(f"écran rond actif Ø{fmt(v['act'])} \nmodule 47,10 × 48,15 (pointillé)")
        if 'voyant confidentialité' in t.get_text() or t.get_text().startswith('LED confidentialité'):
            t.set_text("LED confidentialité Ø1,5\ndead-front ambre, +6 de l'objectif")

def zone_antenne(ax, inner=False):
    """zone antenne : haut et arrière de la tête, hachures légères"""
    z1,z2=70.0,H-1.0
    zs=np.linspace(z1,z2,80)
    xo=-np.sqrt(np.clip(R**2-(zs-cz)**2,0,None))
    if not inner:
        pts=list(zip(xo,zs))+[(0,z2),(0,z1)]
        poly=Polygon(pts,closed=True,facecolor='#7d8cc4',alpha=0.16,edgecolor='#5b6aa8',lw=0.5,hatch='////',zorder=6)
    else:
        xi=-np.sqrt(np.clip(Ri**2-(zs-cz)**2,0,None))
        pts=list(zip(xo,zs))+list(zip(xi[::-1],zs[::-1]))
        poly=Polygon(pts,closed=True,facecolor='#7d8cc4',alpha=0.25,edgecolor='#5b6aa8',lw=0.5,hatch='////',zorder=6)
    ax.add_patch(poly)

# ---------- panneau 2 : profil coté (extérieur)
def panel_profil(ax):
    ax.set_xlim(-130,165); ax.set_ylim(-34,125); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title('Profil coté (avant → droite)',fontsize=9,fontweight='bold',loc='left')
    ax.plot([-90,102],[0,0],color='#999',lw=0.8,zorder=0)
    shade_poly(ax,band(cz,R,0,cut),GRAPH,sphn(0,cz,R))
    shade_poly(ax,band(cz,R,hb,H),IVOIRE,sphn(0,cz,R))
    w=np.sqrt(R**2-(cut+gp/2-cz)**2)
    ax.add_patch(Rectangle((-w,cut),2*w,gp,facecolor='#2a2620',edgecolor=WARM,lw=0.6,zorder=8))
    a1=e-al; a2=e+al
    outer=poly_polar(R+0.5,a1,a2,cz); inner=poly_polar(R-0.8,a2,a1,cz)
    ax.add_patch(Polygon(np.vstack([outer,inner]),closed=True,facecolor=FACE,edgecolor='#000',lw=0.5,zorder=9))
    ax.add_patch(Polygon([(-5.5,H-0.5),(0,H-0.9),(5.5,H-0.5),(5.5,H),(-5.5,H)],facecolor=NOIR,zorder=9))
    yu=-np.sqrt(R**2-(18-cz)**2)
    ax.add_patch(Rectangle((yu-0.3,18-2.2),1.8,4.4,facecolor='#000',edgecolor='#666',lw=0.5,zorder=9))
    zone_antenne(ax,inner=False)
    for zz in (15.0,18.7,22.4,26.1,29.8):
        yy=np.sqrt(R**2-(zz-cz)**2)
        ax.plot([yy-3.2,yy+0.2],[zz,zz],color='#0b0b0c',lw=2.0,zorder=9,solid_capstyle='butt')
    n,up=basis(e); p0=np.array([0,cz]); pe=p0+(R+9)*n
    ax.plot([p0[0],pe[0]],[p0[1],pe[1]],color='#c33',lw=0.7,ls='-.',zorder=15)
    ax.plot([0,R*0.6],[cz,cz],color='#c33',lw=0.5,ls=':',zorder=15)
    ax.plot([0],[cz],marker='+',color='#c33',ms=6,zorder=15)
    # cotes verticales à droite
    xd=R+8
    dim_v(ax,xd,0,H,'H 103,5',side=1)
    dim_v(ax,xd+11,0,cut,'base 36,8',side=1)
    dim_v(ax,xd+22,hb,H,'tête 65,5',side=1)
    for t in ax.texts[-3:]: t.set_rotation(90); t.set_va('center')
    dim_h(ax,-6,-34.5,34.5,'pied Ø69',off=1.0,above=False)
    dim_h(ax,H+9,-R,R,'Ø boule 115',off=1.2)
    for sx in (-1,1): ax.plot([sx*R,sx*R],[cz,H+9],color='#1c4e8a',lw=0.4,ls=':',zorder=1)
    # étiquettes
    gp_=np.array([0,cz])+(R+0.5)*np.array([np.cos(e+al*0.7),np.sin(e+al*0.7)])
    Rl=[(g['z_top']+8,'glass'),(g['z_bot']-4,'marge'),(14,'grille')]
    tr={'glass':(tuple(gp_),f"verre Ø56 galbé, R 57,5\n+25° ; dépasse de 0,5"),
        'marge':((np.cos(e-al)*(R+0.5),cz+np.sin(e-al)*(R+0.5)),f"bord bas z {fmt(g['z_bot'])} :\nmarge {fmt(g['marge'],2)} sous la fente"),
        'grille':((np.sqrt(R**2-(23-cz)**2),23),"grille HP : z 15 → 31")}
    for y,tag in spread(Rl,13): callout(ax,tr[tag][0],tr[tag][1],1,y,R,dx=33)
    Ll=[(H+3,'btn'),(cz+12,'tete'),(cz+1,'ant'),(cut+gp/2+8,'fil'),(18+14,'usb'),(cut*0.4-2,'base')]
    tl={'btn':((-5.5,H-0.5),"bouton Ø11 au pôle"),
        'tete':((-np.sqrt(R**2-(cz+12-cz)**2)*0.97,cz+12),"tête ivoire #ECE8DE"),
        'ant':((-20,86),"zone antenne (hachures) :\nhaut et arrière, sans métal"),
        'fil':((-w,cut+gp/2),"fente 1,2 : anneau d'état"),
        'usb':((yu,18),"USB-C (arrière)"),
        'base':((-np.sqrt(R**2-(cut*0.4-2-cz)**2),cut*0.4-2),"base graphite #2E3135")}
    for y,tag in spread(Ll,13): callout(ax,tl[tag][0],tl[tag][1],-1,y,R,dx=10)

# ---------- panneau 3 : coupe schématique
def panel_coupe(ax):
    ax.set_xlim(-150,150); ax.set_ylim(-56,125); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title('Coupe schématique (HYP encombrements)',fontsize=9,fontweight='bold',loc='left')
    ax.plot([-62,62],[0,0],color='#999',lw=0.8,zorder=0)
    fl=v['floor']
    ax.add_patch(Polygon(band(cz,R,0,cut),facecolor='#9aa0a8',edgecolor='#222',lw=0.9,zorder=1))
    ax.add_patch(Polygon(band(cz,R,hb,H),facecolor='#f3efe4',edgecolor='#222',lw=0.9,zorder=1))
    ax.add_patch(Polygon(band(cz,R,cut,hb),facecolor='#2a2620',edgecolor=WARM,lw=0.6,zorder=2))
    ax.add_patch(Polygon(band(cz,Ri,fl,cut),facecolor='white',edgecolor='#222',lw=0.6,zorder=2))
    ax.add_patch(Polygon(band(cz,Ri,hb,H-WALL),facecolor='white',edgecolor='#222',lw=0.6,zorder=2))
    zone_antenne(ax,inner=True)
    for zz in (15.0,18.7,22.4,26.1,29.8):
        yo=np.sqrt(R**2-(zz-cz)**2); yi=np.sqrt(Ri**2-(zz-cz)**2)
        ax.plot([yi-0.2,yo+0.2],[zz+0.6,zz+0.6],color='#0b0b0c',lw=1.8,zorder=9,solid_capstyle='butt')
    # verre galbé
    outer=poly_polar(R+0.5,e-al,e+al,cz); inner=poly_polar(R-GLASS_T,e+al,e-al,cz)
    ax.add_patch(Polygon(np.vstack([outer,inner]),closed=True,facecolor=FACE,edgecolor='#000',lw=0.6,zorder=9))
    n,up=basis(e); rm=v['mod_d']/2; b0=v['b0']
    cen=np.array([0,cz])+g['Dm']*n+b0*up
    # module AMOLED : plat, hachuré, épaissi à 1,6 pour être lisible
    tv=v['mod_t']; c2=cen-n*tv/2
    pts=rot_rect(ax,c2[0],c2[1],v['mod_d'],tv,e,'#a9c0e6',ec='#1c2f55',z=8,lw=0.8)
    ax.patches[-1].set_hatch('////')
    # carte ronde Ø40
    pc=np.array([0,cz])+(g['Db']-4.0)*n
    rot_rect(ax,pc[0],pc[1],40.0,8.0,e,'#2f8f5b',ec='#124',z=7,alpha=0.95)
    ang_c=e+g['cam_u']/R; ncam=np.array([np.cos(ang_c),np.sin(ang_c)])
    cc=np.array([0,cz])+(Ri-3.2)*ncam
    rot_rect(ax,cc[0],cc[1],8.0,5.0,ang_c,'#4b5fa8',ec='#123',z=8)
    zt=H-WALL-1.2
    ax.add_patch(Rectangle((-v['ring']/2-3,zt-1.6),v['ring']+6,1.6,facecolor='#2f8f5b',edgecolor='#124',lw=0.5,zorder=7))
    ax.add_patch(Polygon([(-v['btn']/2,H-0.4),(0,H-0.9),(v['btn']/2,H-0.4),(v['btn']/2,H),(-v['btn']/2,H)],facecolor=NOIR,zorder=9))
    ax.add_patch(Rectangle((-3,zt-5.2),6,3.6,facecolor='#555',edgecolor='#222',lw=0.5,zorder=7))
    bw,bt=v['batt']; lw_,lt=v['lest']
    # lest en anneau sous le plancher ? non : lest en deux cales latérales ; ici une plaque sous la cellule, décalée
    ax.add_patch(Rectangle((-30,fl),30,lt,facecolor='#444',edgecolor='#111',lw=0.5,zorder=5))
    zb=fl+lt
    # cellule 604050 40 × 50 × 6, décalée vers l'arrière (gauche du profil)
    ax.add_patch(Rectangle((-31,zb),40,bt,facecolor='#e07070',edgecolor='#733',lw=0.6,zorder=6))
    # moteur 15BY vertical, décalé vers l'avant (droite) : corps Ø15 de z 3,5 à 23,5 ; arbre + pignon z 23,5 à 33,5
    MX=0.0
    for (x0,z0,w0,h0,fc) in ((MX-7.5,3.5,15,20,'#c9a227'),(MX-1.5,23.5,3,10,'#bbb'),(MX-5,30.3,10,4.7,'#7a6a2a')):
        ax.add_patch(Rectangle((x0,z0),w0,h0,facecolor=fc,edgecolor='#554',lw=0.7,zorder=6,ls=(0,(3,2)),alpha=0.55))
    # roulement 6806 centré (30×42×7), couronne dentée sur le plateau
    ax.add_patch(Rectangle((-21,29.8),42,7,facecolor='#d8d8dc',edgecolor='#555',lw=0.6,zorder=5))
    ax.add_patch(Rectangle((-15,29.8),30,7,facecolor='white',edgecolor='#555',lw=0.5,zorder=6))
    ax.add_patch(Rectangle((-27,hb),54,4.0,facecolor='#8c8c92',edgecolor='#444',lw=0.5,zorder=6))
    ax.add_patch(Rectangle((-27,hb-3.0),5,3.0,facecolor='#7a6a2a',edgecolor='#443',lw=0.5,zorder=7))
    ax.add_patch(Rectangle((22,hb-3.0),5,3.0,facecolor='#7a6a2a',edgecolor='#443',lw=0.5,zorder=7))
    ax.add_patch(Rectangle((-6,36.8),12,5.2,facecolor='#b9b9bd',edgecolor='#555',lw=0.6,zorder=6,alpha=0.9))
    # Hall + aimant
    ax.add_patch(Rectangle((-24,cut-3.2),3.4,2.2,facecolor='#d34',edgecolor='#611',lw=0.5,zorder=7))
    ax.add_patch(Rectangle((-24,hb),3.4,1.6,facecolor='#222',edgecolor='#000',lw=0.5,zorder=7))
    # LED de l'anneau
    for xx in (-47,47): ax.add_patch(Rectangle((xx-1.2,cut-2.6),2.4,1.6,facecolor=WARM,edgecolor='#886',lw=0.3,zorder=6))
    # HP + USB
    zhp=22.6; yw=np.sqrt(Ri**2-(zhp-cz)**2)
    ax.add_patch(Rectangle((yw-v['hp_t']-1,zhp-14.0),v['hp_t'],28.0,facecolor='#6a8fd0',edgecolor='#235',lw=0.6,zorder=6))
    ax.add_patch(Rectangle((yw-v['hp_t']-1-10,zhp-12.0),10,24.0,facecolor='#c5d4ee',edgecolor='#235',lw=0.5,zorder=5,ls='--'))
    zu=18.0; yu=-np.sqrt(Ri**2-(zu-cz)**2)
    ax.add_patch(Rectangle((yu-0.5,zu-3),9,6,facecolor='#222',edgecolor='#000',lw=0.5,zorder=6))
    th=np.linspace(0.3,2*np.pi-0.3,60)
    ax.plot(26+5*np.cos(th),(hb+2)+3.0*np.sin(th),color='#d33',ls='--',lw=1.0,zorder=12)
    # étiquettes : tête et base à gauche (lignes dans le creux, jamais à travers la face), verre/HP/anneau à droite
    mic_t=(-v['ring']/2-2,zt-1)
    L=[(H-2,'btn'),(zt+1,'mic'),(84,'ant'),(cc[1]+2,'cam'),(cen[1],'mod'),(pc[1]-6,'pcb'),(hb+4,'hub'),(hb-5,'boucle'),(30,'hall'),(24,'rou'),(18,'usb'),(12,'bat'),(4,'lest')]
    tl={'btn':((-5.5,H-0.4),"bouton Ø11, microswitch"),
        'ant':((-52.9,81.4),"zone antenne\n(hachures)"),
        'mic':(mic_t,"carte micros (couronne Ø30)\nreliée à la carte tête par un flex"),
        'cam':(tuple(cc),"module caméra ≈ 8×8×5 (HYP)\ndans la bordure noire"),
        'mod':(tuple(cen),"module AMOLED NoseDisplay plat\n2,57 ; creux ≈ 13,9 au centre"),
        'pcb':(tuple(pc),"carte principale ronde Ø40 × 8\nESP32-S3, caméra, écran, micros, ampli"),
        'hub':((-6,hb+1),"plateau de tête + couronne dentée\n(sous le plateau, z 35 → 38)"),
        'boucle':((21,hb+2),"boucle de service du pivot\n8 à 10 conducteurs, par l'alésage Ø30"),
        'hall':((-24,hb+0.5),"capteur Hall (base)\n+ aimant (plateau)"),
        'rou':((-21,33),"roulement 6806 centré\n(30 × 42 × 7), alésage Ø30"),
        'bat':((-31,zb+bt/2),"cellule 604050 40 × 50 × 6\n1600 mAh, décalée vers l'arrière"),
        'usb':((yu+4,zu),"USB-C (arrière)"),
        'lest':((-30,fl+lt/2),"lest acier ≈ 50 g (HYP)")}
    for y,tag in spread(L,12.5): callout(ax,tl[tag][0],tl[tag][1],-1,y,R,dx=14)
    gp_=np.array([0,cz])+(R+0.5)*np.array([np.cos(e+al*0.75),np.sin(e+al*0.75)])
    Rr=[(gp_[1]+6,'glass'),(cut+gp/2+8,'fil'),(31,'mot'),(8,'hp')]
    tr={'glass':(tuple(gp_),"verre Ø56 galbé (R 57,5),\nextérieur à R + 0,5"),
        'fil':((np.sqrt(R**2-(cut+gp/2-cz)**2),cut+gp/2),"anneau d'état : 3 LED RGB\nsous la fente de 1,2"),
        'mot':((7.5,14),"15BY 1/150 vertical, décalé\nsur le côté (pointillé)\nØ15, ≈ 30 (HYP)"),
        
        'hp':((yw-3,zhp),"HP Ø28 + vol. arr. ≈ 10\nremonté @cad :\nz 8,6 → 36,6 (HYP)"),
        'usb':((yu+4,18),"USB-C (arrière)")}
    for y,tag in spread(Rr,13): callout(ax,tr[tag][0],tr[tag][1],1,y,R,dx=14)

# ---------- panneau 4 : vue de dessus
def panel_dessus(ax):
    ax.set_xlim(-68,125); ax.set_ylim(-92,84); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title('Vue de dessus de la tête',fontsize=9,fontweight='bold',loc='left')
    th=np.linspace(0,2*np.pi,300)
    ax.fill(R*np.cos(th),R*np.sin(th),color=IVOIRE,zorder=1); ax.plot(R*np.cos(th),R*np.sin(th),color='#222',lw=0.9,zorder=2)
    rim=cap_rim(v,g); ax.add_patch(Polygon(rim[:,[0,1]],closed=True,facecolor=FACE,edgecolor='#000',lw=0.6,zorder=4))
    ax.add_patch(Circle((0,0),v['btn']/2,facecolor=NOIR,edgecolor='#000',lw=0.8,zorder=5))
    rr=v['ring']/2
    ax.plot(rr*np.cos(th),rr*np.sin(th),ls=':',color='#999',lw=0.8,zorder=4)
    for az in (45,135,225,315):
        a=np.radians(az); x=rr*np.sin(a); y=rr*np.cos(a)
        ax.add_patch(Circle((x,y),1.5,facecolor='#d9d3c6',edgecolor='#8a847a',lw=0.6,zorder=5)); ax.add_patch(Circle((x,y),0.5,facecolor='#111',zorder=6))
        ax.text(x*1.5,y*1.5,f'{az}°',fontsize=7.5,ha='center',va='center',color='#333',zorder=6)
    ax.annotate('',xy=(0,80),xytext=(0,66),arrowprops=dict(arrowstyle='->',lw=1,color='#555'))
    T(ax,3,73,'avant (face)',fontsize=7.5,color='#555',va='center')
    T(ax,0,-64,'couronne Ø30 · bouton Ø11\nports : cuvette Ø3,0 × 0,3, trou Ø1,0',fontsize=7.5,ha='center',va='top',color='#333')
    T(ax,0,-82,'azimut 0° = avant, sens horaire vu de dessus',fontsize=7.5,ha='center',va='top',color='#666')
    callout(ax,(4,2),"bouton Ø11 (pôle)",1,-8,R,dx=4)
    callout(ax,(14,40),"verre Ø56 en calotte,\nvu de dessus (+25°)",1,42,R,dx=4)

def main(path):
    fig=plt.figure(figsize=(0.1,0.1),dpi=105)
    spans=[300,295,300,193]; ys=[165,165,181,166]
    mx=0.12; top=0.55; bot=0.42
    pw=[s*S2 for s in spans]; ph=max(y*S2 for y in ys)
    W=sum(pw)+mx*(len(pw)+1); Hh=ph+top+bot
    fig.set_size_inches(W,Hh)
    axs=[]; x=mx
    for w_ in pw:
        axs.append(fig.add_axes([x/W,bot/Hh,w_/W,ph/Hh])); x+=w_+mx
    G.XL=(-150,150); G.ZL=(-32,133)
    face_panel(axs[0],v,g,'Vue de face')
    fix_face(axs[0])
    panel_profil(axs[1]); panel_coupe(axs[2]); panel_dessus(axs[3])
    fig.suptitle("orbe — concept V2 figé (G1b) : boule Ø115, écran AMOLED rond 1,75\" (Ø actif 43,76), face en verre galbée, carte ronde Ø40 dans la tête",fontsize=12,fontweight='bold',x=0.005,ha='left',y=0.992)
    fig.text(0.005,0.006,"Cotes en mm. HYP = hypothèse d'ordre de grandeur, à confirmer par @cad / @spark / @parts. Croquis conceptuel, pas une CAO. Anneau d'état représenté éteint. Pointillé sur la face = contour du module écran derrière le verre.",fontsize=8,color='#555')
    fig.canvas.draw(); bad=overlaps(fig)
    fig.savefig(path,facecolor='white'); plt.close(fig); return bad

if __name__=='__main__':
    print('overlaps',main(D+'concept-v2-final.png'))
