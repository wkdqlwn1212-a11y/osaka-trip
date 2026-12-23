#!/bin/bash
# 새 작업 공간에서 원본을 제자리에 풀기: 저장소를 /home/claude/osaka-trip (main) 에 받고, 이 가지를 다른 폴더에 받은 다음 실행
# git clone https://github.com/wkdqlwn1212-a11y/osaka-trip /home/claude/osaka-trip
# git clone -b src --single-branch https://github.com/wkdqlwn1212-a11y/osaka-trip /tmp/srcwt && bash /tmp/srcwt/restore.sh
set -e
D=$(cd "$(dirname "$0")" && pwd)
mkdir -p /home/claude/v42 /home/claude/zn
cp -r $D/v42/. /home/claude/v42/
cp $D/zn/chk.py /home/claude/zn/
cp $D/tmp/* /tmp/
[ -d $D/ph ] && mkdir -p /tmp/ph/p /tmp/ph/ml /tmp/ph/cat && cp $D/ph/* /tmp/ph/
xz -dkc $D/big/g_os_.pkl.xz > /home/claude/v42/g_os_.pkl
xz -dkc $D/big/g_ky_.pkl.xz > /home/claude/v42/g_ky_.pkl
xz -dkc $D/big/poi44.pkl.xz > /tmp/poi44.pkl
xz -dkc $D/big/hl_b.pkl.xz > /tmp/hl_b.pkl
xz -dkc $D/big/index_v41.html.xz > /tmp/index_v41.html
[ -d /home/claude/osaka-trip/.git ] || git clone https://github.com/wkdqlwn1212-a11y/osaka-trip /home/claude/osaka-trip
git -C /home/claude/osaka-trip worktree list | grep -q /tmp/syncwt || { git -C /home/claude/osaka-trip fetch -q origin sync:refs/remotes/origin/sync; git -C /home/claude/osaka-trip worktree add -f --detach /tmp/syncwt origin/sync; }
python3 -c "import playwright" 2>/dev/null || pip install -q --break-system-packages playwright pillow numpy shapely icalendar
echo 다 풀었어요. 확인: bash /tmp/bld.sh
