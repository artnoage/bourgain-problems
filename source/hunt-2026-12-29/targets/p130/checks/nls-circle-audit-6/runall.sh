#!/bin/bash
rm -f out.txt
( for s in $(seq 1 48); do echo "0.04 6 40000 0.01 $s 1 1"; done
  for s in $(seq 1 48); do echo "0.01 6 200000 0.01 $s 1 1"; done
  for s in $(seq 1 24); do echo "0.01 6 200000 0.01 $s 1 0"; done
  for s in $(seq 1 24); do echo "0.01 6 200000 0.01 $s -1 1"; done ) | xargs -P 7 -L 1 ./sim >> out.txt
echo done >> out.txt
