#!/bin/sh
# Mixar Magellos ljud till ljud.m4a. Kör: sh ljud.sh <sökväg till design-guidelines/assets/audio>
# 110 BPM, en takt = 2,1818 s. Bakgrunden börjar på takt 6 (10,909 s), under introts sista ackord,
# spelar 18 hela takter och lämnar över till ljudlogotypen (50,182 s), vars ackord kommer med slutbilden.
set -e
cd "$(dirname "$0")"
ffmpeg -y -loglevel error -i "$1/magello-intro-15s.m4a" -i "$1/magello-bakgrund.m4a" -i "$1/magello-ljudlogotyp.m4a" -filter_complex "
[1]atrim=0:40.85,afade=t=in:d=0.4,afade=t=out:st=39.27:d=1.5,volume=-3dB,adelay=10909:all=1[b];
[2]adelay=50182:all=1[l];
[0][b][l]amix=inputs=3:normalize=0,alimiter=limit=0.89:level=0,apad,atrim=0:58.47" -ar 48000 -c:a aac -b:a 192k ljud.m4a
