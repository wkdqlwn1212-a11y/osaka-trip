import pickle,sys
sys.path[:0]=['/home/claude/v42']
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
import shape as SP,atlas_d
from shapely.geometry import box
G,o,F=pickle.load(open('/home/claude/v42/adm/geo.pkl','rb'));LN=pickle.load(open('/home/claude/v42/adm/ln.pkl','rb'))
C={z['k']:z['c'] for z in atlas_d.Z};SEA,L0=pickle.load(open('/home/claude/v42/adm/sea.pkl','rb'))
from atlas_g import eo
from shapely.geometry import Polygon
WAT=eo([Polygon(p).buffer(0) for p in SP.geo(SP.B['w'],2) if len(p)>3])
def go(bb,out,size,dpi=75):
  fig,ax=plt.subplots(figsize=size);X=box(*bb);ax.set_facecolor('#f4f1ea')
  def fl(g,**k):
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
      if q.geom_type=='Polygon' and q.intersects(X):
        from matplotlib.path import Path;from matplotlib.patches import PathPatch
        import numpy as np
        v=[];c=[]
        for r in [q.exterior]+list(q.interiors):
          p=np.array(r.coords)[:,:2];v+=p.tolist();c+=[Path.MOVETO]+[Path.LINETO]*(len(p)-2)+[Path.CLOSEPOLY]
        ax.add_patch(PathPatch(Path(v,c),**k))
  for k,g in G.items():fl(g,facecolor=C[k[0]],alpha=.2 if '-0' in k else .46,lw=0)
  fl(SEA.intersection(X),facecolor='#a9d2ec',lw=0);fl(WAT.intersection(X),facecolor='#a9d2ec',lw=0)
  for t,a,b,l in sorted(LN,key=lambda x:x[0]):
    if l.intersects(X):x,y=l.xy;ax.plot(x,y,color='#1b2530',lw={1:.5,2:1.3,3:2.6}[t],alpha={1:.45,2:.8,3:1}[t])
  ax.set_xlim(bb[0],bb[2]);ax.set_ylim(bb[3],bb[1]);ax.set_aspect('equal');plt.tight_layout();plt.savefig(out,dpi=dpi);plt.close()
go((-13500,-12500,10500,10500),'/tmp/zg/g1.png',(15,14.4),70)
go((-39000,-43500,24000,46500),'/tmp/zg/g2.png',(8,11.4),60)
