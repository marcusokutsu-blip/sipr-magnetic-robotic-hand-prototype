# SIPR Magnetic Robotic Hand — Prototype Deliverable

Prototype-ready package prioritizing feasibility, net-neutral materials, cost, off-the-shelf components, and speed to first working unit. Optimized version removes the off-the-shelf constraint after validation.

## Contents

- [SIPR_Magnetic_Hand_Prototype_Feasibility.md](SIPR_Magnetic_Hand_Prototype_Feasibility.md) — feasibility, BOM, materials, timeline
- [SIPR_Magnetic_Hand_Optimized.md](SIPR_Magnetic_Hand_Optimized.md) — production target
- [sim/sipr_hand_prototype_sim.py](sim/sipr_hand_prototype_sim.py) — multi-finger residual + kinematic simulation
- Prior residual controller notes retained in SIPR project

## Prototype targets

- Residual force 8–15 N at 2–4 mm gap (fine-motor demonstration)
- Cost < $250 with catalog parts
- Time to first residual-controlled grasp: under 1 week
- Materials: recyclable PETG/PLA, ferrite + limited NdFeB, full disassembly
- Residual token (R, H, G, L) with ligament latching and thermal ceiling

## Simulation

```bash
cd sim
pip install numpy matplotlib pillow
python sipr_hand_prototype_sim.py
```

Produces residual dynamics plots and a grasp animation GIF showing fingers closing under residual control.

## House rules

Given first. Constitutive second. Open named. No fifth face. Hardware and residual controller co-designed.

Author: Marcus Scott Okutsu · Independent researcher · Clovis, California · 2026-12-03
