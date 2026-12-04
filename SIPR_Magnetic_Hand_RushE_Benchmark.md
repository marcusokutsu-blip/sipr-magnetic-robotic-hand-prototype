# SIPR Magnetic Hand — Rush E Speed Benchmark

Locked 3 December 2026

Author. Marcus Scott Okutsu · Independent researcher · Clovis, California

Speed of movement is a top-priority requirement, co-equal with feasibility. Benchmark is being able to play Rush E (Sheet Music Boss): a speed-limit piano piece, not a score this desk transcribed.

This file is the internal piano baseline only. Finger speed against other hands is in SIPR_Magnetic_Hand_Comparison.md, on their published tests. No placement number is used.

## Bar

Full-speed arrangements list 207–220 BPM. The bar used here is 32nd-note motion at 208 BPM:

208/60 × 8 = 27.7 note onsets per second

on one voice. Same-finger repeats must clear 16 notes/s (published pianist trill mean is 10.1 notes/s). Two-finger trill bar is 20 notes/s. A six-note chord must land inside 5 ms. Piano key dip is 10 mm, firm downweight 0.8 N.

## Result

| Check | Bar | Prototype | Optimized |
|---|---|---|---|
| Key down | — | 14.9 ms | 5.3 ms |
| Key up | — | 27.2 ms | 3.1 ms |
| Same-finger repeat | ≥ 16 notes/s | 23.8 PASS | 118.8 PASS |
| Two-finger trill | ≥ 20 notes/s | 47.5 PASS | 237.5 PASS |
| Five-finger run | ≥ 27.7 notes/s | 67.1 PASS | 188.0 PASS |
| Chord onset skew | ≤ 5 ms | 4.0 ms PASS | 0.4 ms PASS |
| Power, five-finger run | thermal wall | 0.74 W | 0.18 W |

The return stroke is the limit inside this test: passive TPU is 27 ms, almost twice the downstroke. Active return is what the optimized version buys. A one-finger melody is limited by the 42 ms full cycle (23.8 notes/s), so a 27.7 notes/s line needs at least two fingers alternating.

Constitutive only. No fifth face. No claim the piece has been played.
