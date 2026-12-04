# SIPR Magnetic Robotic Hand — Prototype Deliverable

Feasibility and speed are co-equal. The piano stroke is an internal baseline. Comparison with other hands uses their published tests: joint speed in degrees per second, hand-close time, and fingertip force.

Sandbox only. The hand has not been measured. No placement or printed-slop figure is reported.

## License

MIT. Copyright (c) 2026 Marcus Scott Okutsu. Same terms as the SIPR meteorological residual engine. See [LICENSE](LICENSE).

## Contents

- [SIPR_Magnetic_Hand_Comparison.md](SIPR_Magnetic_Hand_Comparison.md) — catalog-matched speed and fingertip force
- [sim/sipr_hand_catalog_benchmark.py](sim/sipr_hand_catalog_benchmark.py) — those tests
- [SIPR_Magnetic_Hand_RushE_Benchmark.md](SIPR_Magnetic_Hand_RushE_Benchmark.md) — piano baseline only, not the comparison
- [SIPR_Magnetic_Hand_Prototype_Feasibility.md](SIPR_Magnetic_Hand_Prototype_Feasibility.md) — BOM, materials, timeline
- [SIPR_Magnetic_Hand_Optimized.md](SIPR_Magnetic_Hand_Optimized.md) — production target

## Catalog results (sandbox)

- Prototype flexion, average over 0–90°: 384°/s in 234 ms. Inspire four-finger rating is 260°/s.
- Prototype hand close: 234 ms. Inspire E2/F1 list 0.8 s.
- Prototype fingertip force at full close: 3.0 N. Inspire finger is 10 N, thumb 15 N, Shadow DEX-EE at least 8 N. Mid-stroke is 0.17 N.

## Simulation

```bash
cd sim
python sipr_hand_catalog_benchmark.py
```

## House rules

Given first. Constitutive second. Open named. No fifth face. Simulated numbers are not hardware results.

Author: Marcus Scott Okutsu · Independent researcher · Clovis, California · 2026-12-03
