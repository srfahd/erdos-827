#!/bin/zsh
# batch of single-pivot annealing runs; results appended to out_anneal.txt
cd scratch/pinned-e5
: > out_anneal.txt
run() { ./anneal_pivot $1 $2 $3 $4 $5 >> out_anneal_$1_$2.txt 2>&1 }
for cfg in "8 6 400000 6" "12 6 400000 6" "12 10 400000 6" "16 8 400000 6" "16 12 400000 6" "20 10 300000 6" "20 16 300000 6" "24 12 300000 4" "24 20 300000 4" "32 16 200000 3" "32 24 200000 3" "40 20 150000 2"; do
  set -- ${=cfg}
  ( : > out_anneal_$1_$2.txt; for seed in 1 2 3; do run $1 $2 $3 $4 $seed; done ) &
done
wait
/bin/cat out_anneal_*_*.txt > out_anneal.txt
echo done
