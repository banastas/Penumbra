#!/bin/sh
# Rebuild the BMP working copies the scripts read. Run from the repo root.
for n in 5956 5957 5958 5959 5960 5961; do sips -s format bmp pan/AS11-40-$n.jpg --out pan/f$n.bmp >/dev/null; done
for n in 5872 5873 5875; do sips -s format bmp ppl/AS11-40-$n.jpg --out ppl/AS11-40-$n.bmp >/dev/null; done
sips -s format bmp lro/M175124932R_AP11_25cm.tif --out lro/map.bmp >/dev/null
