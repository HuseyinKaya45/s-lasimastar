#!/bin/bash
indir(){ for p in $(seq $1 3 2150); do f=ham/$p.html; if [ ! -s $f ]; then curl -sS -m 40 --retry 3 --retry-delay 2 -A "Mozilla/5.0" -o $f https://shamela.ws/book/2348/$p || true; sleep 0.35; fi; done; }
indir 1 & indir 2 & indir 3 & wait
ls ham | wc -l
