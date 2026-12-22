import json,sys
o=json.load(open('/tmp/syncwt/state.json'));D=json.load(open('plans43.json'));P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'))
n=dict(o);n['ts']=P['ts'];n['cur']='A';n['plans']=json.dumps(D['N'],ensure_ascii=False);n['x']=json.dumps(D['X'],ensure_ascii=False)
json.dump(n,open(sys.argv[1],'w'),ensure_ascii=False);print({k:(v if len(str(v))<60 else len(str(v))) for k,v in n.items()})
