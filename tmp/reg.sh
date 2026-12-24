cd /tmp; rm -f /tmp/ph/r_*.log
python3 rt.py c 390x760 > /tmp/ph/r_rt.log 2>&1
python3 navmonkey.py c 390x760 41 140 > /tmp/ph/r_nm1.log 2>&1
python3 navmonkey.py c 1180x800 5 70 > /tmp/ph/r_nm2.log 2>&1
python3 zt.py c 1180x800 > /tmp/ph/r_zt.log 2>&1
python3 allp.py c 360x640 > /tmp/ph/r_all.log 2>&1
python3 nan.py 390x760 > /tmp/ph/r_nan.log 2>&1
echo done > /tmp/ph/r_done.log
