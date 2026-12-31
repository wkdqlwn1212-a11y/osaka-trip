# 산 높이(AWS Terrain Tiles, z10) → 100m 격자. 산인지 아닌지는 지금 지도의 산 자료와 가장 비슷한 기준으로 정해요
import numpy as np,math,json,base64
from PIL import Image
Z=10;N=2**Z;X0T,X1T,Y0T,Y1T=895,899,402,407;S='/tmp/k/dem/'
def mosaic():
  A=np.zeros(((Y1T-Y0T+1)*256,(X1T-X0T+1)*256),np.float32)
  for x in range(X0T,X1T+1):
    for y in range(Y0T,Y1T+1):
      p=np.asarray(Image.open(f'{S}{Z}_{x}_{y}.png').convert('RGB')).astype(np.float32);A[(y-Y0T)*256:(y-Y0T+1)*256,(x-X0T)*256:(x-X0T+1)*256]=p[...,0]*256+p[...,1]+p[...,2]/256-32768
  return A
def sample(A,la,lo):
  fx=((lo+180)/360*N-X0T)*256-.5;fy=((1-np.log(np.tan(np.radians(la))+1/np.cos(np.radians(la)))/math.pi)/2*N-Y0T)*256-.5
  i=np.clip(np.floor(fy).astype(int),0,A.shape[0]-2);j=np.clip(np.floor(fx).astype(int),0,A.shape[1]-2);u=np.clip(fy-i,0,1);v=np.clip(fx-j,0,1)
  return (A[i,j]*(1-u)*(1-v)+A[i+1,j]*u*(1-v)+A[i,j+1]*(1-u)*v+A[i+1,j+1]*u*v)
def grid(x0,z0,x1,z1,cs=100):
  xs=np.arange(x0+cs/2,x1,cs);zs=np.arange(z0+cs/2,z1,cs);la=34.67-zs/110950;lo=135.5+xs/91553;LA,LO=np.meshgrid(la,lo,indexing='ij');return sample(mosaic(),LA,LO)
def relief(H,r):
  from scipy.ndimage import maximum_filter,minimum_filter
  return maximum_filter(H,2*r+1)-minimum_filter(H,2*r+1)
if __name__=='__main__':
  D='/home/claude/osaka-trip/plan/data/';city=np.load('/home/claude/v42/city.npy');tj=json.load(open(D+'terrain.json'));m=np.frombuffer(base64.b64decode(tj['m']),np.uint8).reshape(tj['ny'],tj['nx']);We,So,Ea,No=tj['bbox']
  x0,z0,x1,z1=-20000,-45400,43900,-20000;H=grid(x0,z0,x1,z1);nz,nx=H.shape
  zs=z0+(np.arange(nz)+.5)*100;xs=x0+(np.arange(nx)+.5)*100;la=34.67-zs/110950;lo=135.5+xs/91553
  yy=np.clip(np.round((No-la)/(No-So)*(tj['ny']-1)).astype(int),0,tj['ny']-1);xx=np.clip(np.round((lo-We)/(Ea-We)*(tj['nx']-1)).astype(int),0,tj['nx']-1)
  T=m[np.ix_(yy,xx)];ci=np.clip(((zs+45489.5)/100).astype(int),0,city.shape[0]-1);cj=np.clip(((xs+56763.6)/100).astype(int),0,city.shape[1]-1);Cc=city[np.ix_(ci,cj)]
  M=(T==1)&(Cc==0);print('산',M.mean().round(3),'종류',np.unique(T,return_counts=True),'높이',H.min(),H.max())
  best=[]
  for r in(1,2,3,4):
    R=relief(H,r)
    for t in(20,30,40,50,60,80,100):
      for h in(0,60,100,150):
        P=(R>t)&(H>h);best.append((round(float((P==M).mean()),4),r,t,h,round(float(P.mean()),3)))
  print(sorted(best,reverse=True)[:8])
