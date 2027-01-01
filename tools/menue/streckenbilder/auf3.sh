cd /home/user/F1Racing; S=/tmp/claude-0/s/586316409242/scratchpad; k=$1; p=$2; rm -rf $S/neu2/$k; mkdir -p $S/neu2/$k
sed -e "s|__VIEWS__|$(python3 $S/cand.py $k)|" -e 's|__view(...v);|__view(...v);window.__camFix.fov=v[6]\|\|55;|' $S/neu.js > $S/neu2/$k.js
timeout 420 python3 tools/pruefen/probe.py $k --gfx ultra --size 1280,718 --out $S/neu2/$k --port $p --script $S/neu2/$k.js > $S/neu2/$k.log 2>&1; echo FERTIG >> $S/neu2/$k.log
