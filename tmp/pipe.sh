set -e
cd /home/claude/v42
python3 plan43.py > /tmp/plan.txt; head -12 /tmp/plan.txt; grep '!!' /tmp/plan.txt || true
python3 - <<'P'
import json,time
F='/home/claude/osaka-trip/plan/data/plans.json';D=json.load(open('plans43.json'));p=json.load(open(F));p['plans']=D['N'];p['ts']=int(time.time()*1000);json.dump(p,open(F,'w'),ensure_ascii=False,separators=(',',':'));print('ts',p['ts'])
P
python3 store44.py > /tmp/s44.txt; tail -2 /tmp/s44.txt
python3 guide.py | tail -2
python3 hl43.py | tail -2
cp /tmp/index_v41.html /home/claude/osaka-trip/plan/index.html && python3 edit43.py | tail -3 && python3 /home/claude/zn/chk.py
python3 web/build.py | tail -3
