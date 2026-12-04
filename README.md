# SIPR Magnetic Robotic Hand — Prototype Deliverable

Prototype-ready package. Feasibility and speed of movement are co-equal priorities. Speed bar is Rush E: 27.7 note onsets per second. Then net-neutral materials, cost, off-the-shelf parts, and time to first unit.

Sandbox simulations only. Nothing in this repository is a measured hand.

## License

MIT. Copyright (c) 2026 Marcus Scott Okutsu. Same terms as the SIPR meteorological residual engine. See [LICENSE](LICENSE).

## Contents

- [SIPR_Magnetic_Hand_Prototype_Feasibility.md](SIPR_Magnetic_Hand_Prototype_Feasibility.md) — feasibility, BOM, materials, timeline
- [SIPR_Magnetic_Hand_Optimized.md](SIPR_Magnetic_Hand_Optimized.md) — production target
- [SIPR_Magnetic_Hand_RushE_Benchmark.md](SIPR_Magnetic_Hand_RushE_Benchmark.md) — speed bar: Rush E, 27.7 notes/s
- [SIPR_Magnetic_Hand_Comparison.md](SIPR_Magnetic_Hand_Comparison.md) — sandbox results set next to published hands
- [sim/sipr_hand_rush_e_speed.py](sim/sipr_hand_rush_e_speed.py) — down/up stroke, trill, run, placement

## Prototype targets

- Same-finger repeat ≥ 16 notes/s, two-finger trill ≥ 20, pipelined run ≥ 28
- Placement ≤ 1 mm (black keys). Printed ±2 mm is a white-key demonstrator only
- Residual force 8–15 N at 2–4 mm gap
- Cost < $250 with catalog parts
- Time to first residual-controlled grasp: under 1 week
- Materials: recyclable PETG/PLA, ferrite + limited NdFeB, full disassembly
- Residual token (R, H, G, L) with ligament latching and thermal ceiling

## Simulation

```bash
cd sim
python sipr_hand_rush_e_speed.py
```

## House rules

Given first. Constitutive second. Open named. No fifth face. Hardware and residual controller co-designed. Simulated numbers are not hardware results.

Author: Marcus Scott Okutsu · Independent researcher · Clovis, California · 2026-12-03
