#!/bin/bash
# iki kol halinde, nazik aralıkla indir
indir(){ for p in $(seq $1 2 1346); do f=ham/$p.html; if [ ! -s $f ]; then curl -sS -m 40 --retry 3 --retry-delay 2 -A "Mozilla/5.0" -o $f https://shamela.ws/book/21590/$p || true; sleep 0.4; fi; done; }
indir 1 & indir 2 & wait
ls ham | wc -l
