# 꺾인 길을 사람이 걷는 모양처럼 둥글게
import math
def rdp(P,t):
  if len(P)<3:return [list(p) for p in P]
  a,b=P[0],P[-1];L=math.dist(a,b);m=0;k=0
  for i in range(1,len(P)-1):
    p=P[i];d=abs((b[0]-a[0])*(a[1]-p[1])-(a[0]-p[0])*(b[1]-a[1]))/L if L>1e-6 else math.dist(a,p)
    if d>m:m=d;k=i
  if m<=t:return [list(a),list(b)]
  return rdp(P[:k+1],t)[:-1]+rdp(P[k:],t)
def fillet(P,r,step=11):
  P=[p for i,p in enumerate(P) if i==0 or math.dist(p,P[i-1])>.05]
  if len(P)<3:return P
  o=[P[0]]
  for i in range(1,len(P)-1):
    a,v,b=P[i-1],P[i],P[i+1];la,lb=math.dist(a,v),math.dist(v,b)
    h1=math.atan2(v[1]-a[1],v[0]-a[0]);h2=math.atan2(b[1]-v[1],b[0]-v[0]);t=abs((h2-h1+math.pi)%(2*math.pi)-math.pi)*180/math.pi
    if t<5:o.append(v);continue
    c=min(r,la*.48,lb*.48)
    p=[v[0]+(a[0]-v[0])*c/la,v[1]+(a[1]-v[1])*c/la];q=[v[0]+(b[0]-v[0])*c/lb,v[1]+(b[1]-v[1])*c/lb];n=max(2,int(t/step))
    for k in range(n+1):
      u=k/n;o.append([(1-u)**2*p[0]+2*u*(1-u)*v[0]+u*u*q[0],(1-u)**2*p[1]+2*u*(1-u)*v[1]+u*u*q[1]])
  o.append(P[-1]);return o
def smooth(P,tol=1.0,r=8,passes=2):
  Q=rdp([list(map(float,p[:2])) for p in P],tol)
  Q=fillet(Q,r)
  if passes>1:Q=fillet(rdp(Q,.12),r*.6)
  Q=rdp(Q,.07);return [[round(x,1),round(z,1)] for x,z in Q]
def cum(P):
  S=[0]
  for a,b in zip(P,P[1:]):S.append(S[-1]+math.dist(a,b))
  return S
def project(P,S,x,z,s0=0):
  B=None
  for i in range(len(P)-1):
    if S[i+1]<s0-1:continue
    a,b=P[i],P[i+1];L=math.dist(a,b) or 1;t=max(0,min(1,((x-a[0])*(b[0]-a[0])+(z-a[1])*(b[1]-a[1]))/L/L));q=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t);d=math.dist(q,(x,z));s=S[i]+L*t
    if s<s0:continue
    c=d+max(0,s-s0)*.012
    if B is None or c<B[0]:B=(c,s,q)
  return B
