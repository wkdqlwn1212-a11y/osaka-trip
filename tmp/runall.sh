cd /tmp
f(){ grep -v agent-proxy | cut -c1-260 | tail -$1; }
{ timeout 118 python3 /tmp/rt.py c 390x760 2>&1 | f 1; timeout 118 python3 /tmp/allp.py c 360x640 2>&1 | f 3; timeout 118 python3 /tmp/navmonkey.py c 390x760 11 170 2>&1 | f 3; timeout 118 python3 /tmp/navmonkey.py w 390x664 12 120 2>&1 | f 3; timeout 118 python3 /tmp/swp.py 360x640 2>&1 | f 1; } > /tmp/ra1.txt 2>&1 &
{ timeout 118 python3 /tmp/kbd.py 2>&1 | f 3; timeout 118 python3 /tmp/sptest.py c 390x760 2>&1 | f 5; timeout 118 python3 /tmp/drag.py 2>&1 | f 3; timeout 118 python3 /tmp/navmonkey.py c 412x780 13 170 2,1010 2>&1 | f 3; timeout 100 python3 /tmp/lvback.py c 390x760 2>&1 | f 1; timeout 118 python3 /tmp/rt.py c 1180x800 2>&1 | f 1; timeout 118 python3 /tmp/navmonkey.py c 1180x800 14 140 2>&1 | f 3; } > /tmp/ra2.txt 2>&1 &
wait; echo done > /tmp/ra.done
