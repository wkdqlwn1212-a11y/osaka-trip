# 작업 원본을 src 가지 작업 폴더로 옮기기
set -e
S=/home/claude/v42;D=/tmp/srcwt
mkdir -p $D/v42 $D/tmp $D/zn $D/big
find $D/v42 -mindepth 1 -delete
tar -C $S --exclude=./ov --exclude=__pycache__ --exclude=./web_v42_bak --exclude='./g_*.pkl' --exclude='*.log' -cf - . | tar -C $D/v42 -xf -
pk(){ [ -f "$1" ] || return 0; if [ ! -f "$2" ] || [ "$1" -nt "$2" ];then xz -T0 -6 -c "$1" > "$2";fi; }
pk $S/g_os_.pkl $D/big/g_os_.pkl.xz;pk $S/g_ky_.pkl $D/big/g_ky_.pkl.xz;pk /tmp/poi44.pkl $D/big/poi44.pkl.xz;pk /tmp/index_v41.html $D/big/index_v41.html.xz;pk /tmp/hl_b_s.pkl $D/big/hl_b.pkl.xz
for f in pipe.sh bld.sh still.py dbg5.py dump1.py lv1.py lvall.py lvgps.py lvask.py lvgap.py lvwr.py lvtx.py lvwx.py lvmonkey.py lvoff.py lvday.py navall.py mont.py mont2.py srcsync.sh v3all.py v3gps.py mv3.py sw3.py u3.py a_lvgps.py a_lvgap.py a_lvwr.py pr.py dn.py allq2.py mont3.py allq3.py allp.py rt.py h1.py shot.sh real.py real.sh navmonkey.py lvback.py sptest.py kbd.py drag.py swp.py aptest.py ev.py runall.sh dbg.py dbg3.py live1.py a_lvgap2.py nan.py seq.py again.py wide.py livewalk.py liveshot.py sptest2.py cont.js gaps.js phs.py fms.py ds.py ds2.py ds1w.py zt.py ztall.py tapt.py live31.py perf.py bq.py reg.sh ls2.py ds5.py ds6.py bft.py fmall.py live25.py wx1.py ls3.py;do if [ -f /tmp/$f ];then cp /tmp/$f $D/tmp/;fi;done
cp /home/claude/zn/chk.py $D/zn/;cp /tmp/prodt.py $D/tmp/
mkdir -p $D/shop/out $D/shop/cvs;for f in cvt.py ov.py gpr.py ph.py sheet.py kku.py cvu.py shot.py phmap.txt ph_no.txt ph_drop.txt ja_new.json kku.json;do [ -f /tmp/e/$f ] && cp /tmp/e/$f $D/shop/;done
cp /tmp/ag2/out/*.json $D/shop/out/;cp /tmp/cvs/crawl.py /tmp/cvs/crawl2.py /tmp/cvs/lawnew.py /tmp/cvs/match.py $D/shop/cvs/;cp /tmp/ag2/drug_work/kk.py $D/shop/;cp /tmp/ag2/RESUME.md $D/shop/
mkdir -p $D/ph;for f in hm.py ml.py cat.py catq.py catq.txt sr.py pick.py lic.py mkp.py lay.py exs.py dl.py pick.json lic.json;do [ -f /tmp/ph/$f ] && cp /tmp/ph/$f $D/ph/;done;true
# ag2x: 에이전트 일감 · 도우미 · 장소 확인 결과
mkdir -p $D/ag2/aud;for f in PLAN.md BRIEF2.md yt.js ap.py fs.py rv.py au.py;do [ -f /tmp/ag2/$f ] && cp /tmp/ag2/$f $D/ag2/;done;cp /tmp/ag2/r2/aud/AUD.md /tmp/ag2/r2/aud/*.json $D/ag2/aud/;true
# adm 받기 도구 (구 · 동 경계)와 크게 찍기
mkdir -p $D/zg;for f in q.py zdef.py pv2.py chk.py;do [ -f /tmp/zg/$f ] && cp /tmp/zg/$f $D/zg/;done;[ -f /tmp/e/one.py ] && cp /tmp/e/one.py $D/tmp/;true
