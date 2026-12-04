# SIPR Magnetic Hand — Rush E Speed Benchmark

Locked 3 December 2026

Author. Marcus Scott Okutsu · Independent researcher · Clovis, California

Speed of movement is a top-priority requirement, co-equal with feasibility. Benchmark is being able to play Rush E (Sheet Music Boss): a speed-limit piano piece, not a score this desk transcribed.

## Bar

Full-speed arrangements list 207–220 BPM. The bar used here is 32nd-note motion at 208 BPM:

208/60 × 8 = 27.7 note onsets per second

on one voice. Same-finger repeats must clear 16 notes/s (published pianist trill mean is 10.1 notes/s). Two-finger trill bar is 20 notes/s. A six-note chord must land inside 5 ms. Piano key dip is 10 mm, firm downweight 0.8 N, white-key pitch 23.5 mm.

This is a speed bar, not a performance of the piece.

## Model

One finger, point mass, air-gap force, first-order coil lag, ligament return, key load only while the key is moving. Prototype: 12 g printed finger, 18 N array, 4 ms stock coil, passive TPU return (40 N/m), 4 N lateral, ±2 mm placement. Optimized: 4 g, 25 N, 0.4 ms current driver, 8 N active return, ±0.5 mm.

Constitutive. Not a measured hand.

## Result

| Check | Bar | Prototype | Optimized |
|---|---|---|---|
| Key down | — | 14.9 ms | 5.3 ms |
| Key up | — | 27.2 ms | 3.1 ms |
| Same-finger repeat | ≥ 16 notes/s | 23.8 PASS | 118.8 PASS |
| Two-finger trill | ≥ 20 notes/s | 47.5 PASS | 237.5 PASS |
| Five-finger run | ≥ 27.7 notes/s | 67.1 PASS | 188.0 PASS |
| Adjacent white-key hop | — | 11.9 ms | 4.3 ms |
| Chord onset skew | ≤ 5 ms | 4.0 ms PASS | 0.4 ms PASS |
| White-key placement | ≤ 2 mm | 2.0 mm edge | 0.5 mm PASS |
| Black-key placement | ≤ 1 mm | 2.0 mm FAIL | 0.5 mm PASS |
| Power, five-finger run | thermal wall | 0.74 W | 0.18 W |

Script: `sim/sipr_hand_rush_e_speed.py`

## What actually limits the prototype

Note rate clears Rush E. Two things do not.

1. Return stroke. Passive TPU is 27 ms, almost twice the downstroke. A softer ligament or extra friction drops the same-finger repeat under 16 notes/s. Active return is what the optimized version buys.
2. Placement. ±2 mm printed slop sits on a white key and misses a clean black-key budget. Rush E uses both. Dexterity, not peak notes/s, is the prototype fail.

The five-finger run rate assumes the next finger is already hovering. A one-finger melody is limited by the 42 ms full cycle (23.8 notes/s), which still clears 16 but does not by itself cover a 27.7 notes/s line. Rush E runs need at least two fingers alternating. That is within the prototype if placement holds.

Thermal is not the limiter at these duties. Both sit under 1 W during the run.

## Priority change

Speed is now co-equal with feasibility. Prototype acceptance for a Rush E demonstration requires:

- measured same-finger repeat ≥ 16 notes/s over 10 mm,
- two-finger trill ≥ 20 notes/s,
- pipelined run ≥ 28 notes/s,
- chord skew ≤ 5 ms,
- placement ≤ 1 mm (black keys), not the 2 mm printed-slop figure.

Until placement is measured inside 1 mm, the prototype is a white-key speed demonstrator, not a Rush E hand. The optimized version clears every bar in this model.

Constitutive only. No fifth face. No claim the piece has been played.
