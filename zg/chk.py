import pickle
G,o,F=pickle.load(open('/home/claude/v42/adm/geo.pkl','rb'))
b=[(k,round(F[k].area/1e6,2),round(G[k].area/1e6,2) if k in G else 0) for k in F if k not in G or abs(F[k].area-G[k].area)>.02*F[k].area+3e4]
print('넓이가 달라진 면',b);print('떨어진 조각',{k:[round(p.area/1e6,3) for p in g.geoms] for k,g in G.items() if hasattr(g,'geoms')})
