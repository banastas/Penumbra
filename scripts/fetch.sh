#!/bin/sh
# Download original-film scans. Usage: ./fetch.sh 5850 5862 ...  (run from the repo root)
for n in "$@"; do
  mkdir -p raw$n
  curl -sL -C - --retry 5 --retry-delay 5 -A "Mozilla/5.0" "https://tothemoon.im-ldi.com/data_a70/AS11/raw/AS11-40-$n.tif" -o raw$n/AS11-40-$n.tif
  echo "$n $(stat -f %z raw$n/AS11-40-$n.tif)"
done
