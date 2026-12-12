import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Arc
PUR='#611bb8'; LIL='#f3ecfb'; F=dict(family='DejaVu Sans')
fig,ax=plt.subplots(figsize=(6.4,7.4)); ax.set_xlim(0,6.4); ax.set_ylim(0,7.4); ax.set_aspect('equal'); ax.axis('off')
def comp(cx,cy,w,h,t1,t2):
    ax.add_patch(Rectangle((cx-w/2,cy-h/2),w,h,fc=LIL,ec=PUR,lw=1.4,zorder=3))
    for dy in (0.14,-0.14): ax.add_patch(Rectangle((cx-w/2-0.07,cy+dy-0.045),0.14,0.09,fc=LIL,ec=PUR,lw=1.0,zorder=4))
    ax.text(cx,cy+0.07,t1,ha='center',va='center',fontsize=9.5,fontweight='bold',zorder=5,**F)
    ax.text(cx,cy-0.13,t2,ha='center',va='center',fontsize=7.5,zorder=5,**F)
def ln(x1,y1,x2,y2): ax.plot([x1,x2],[y1,y2],color='#333333',lw=1.2,zorder=2)
def ball(cx,cy): ax.add_patch(Circle((cx,cy),0.085,fc='#fffbd1',ec=PUR,lw=1.3,zorder=4))
def label(x,y,t,ha='left'): ax.text(x,y,t,ha=ha,va='center',fontsize=7.5,zorder=5,**F)
def v_iface(x,ycons,yball,yprov,name,dx=0.22):
    """consumidor arriba (semicírculo superior), proveedor abajo (bola)"""
    ball(x,yball); ax.add_patch(Arc((x,yball),0.34,0.34,theta1=0,theta2=180,ec=PUR,lw=1.3,zorder=4))
    ln(x,ycons,x,yball+0.17); ln(x,yball-0.085,x,yprov); label(x+dx,yball,name)
def h_iface(xball,y,ycons_pt,xprov,name):
    """consumidor a la izquierda (semicírculo izquierdo), proveedor a la derecha (bola)"""
    ball(xball,y); ax.add_patch(Arc((xball,y),0.34,0.34,theta1=90,theta2=270,ec=PUR,lw=1.3,zorder=4))
    ln(ycons_pt[0],ycons_pt[1],xball-0.17,y); ln(xball+0.085,y,xprov,y); label(xball,y+0.27,name,'center')
ax.add_patch(Rectangle((0.85,0.6),2.75,4.75,fc='none',ec='#777777',lw=1.0,ls='--',zorder=1))
label(2.2,5.18,'Aplicación web (PHP)','center')
X=2.2
comp(X,6.85,2.0,0.6,'Navegador','HTML, CSS, Bootstrap')
comp(X,4.75,2.0,0.6,'Controladores web','scripts PHP')
comp(X,3.15,2.0,0.6,'Gestores','lógica de negocio')
comp(X,1.55,2.0,0.6,'Repositorios','acceso a datos')
comp(5.3,1.95,1.7,0.6,'Base de datos','MySQL')
comp(5.3,0.85,1.7,0.6,'Almacén de audio','ficheros en disco')
v_iface(X,6.55,5.95,5.05,'HTTPS')
v_iface(X,4.45,4.0,3.45,'API de gestores')
v_iface(X,2.85,2.4,1.85,'API de repositorios')
h_iface(4.1,1.95,(3.2,1.7),4.45,'SQL (PDO)')
h_iface(4.1,0.85,(3.2,1.4),4.45,'Ficheros')
plt.subplots_adjust(0,0,1,1)
fig.savefig('f2.png',dpi=200,facecolor='white')
