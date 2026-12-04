# SIPR Magnetic Robotic Hand — Prototype Feasibility Package

**Priority order:** feasibility → net-neutral materials → cost → off-the-shelf components → time to first working prototype.

Locked constitutive residual controller from prior notes is retained. Hardware designed together with residual token (R, H, G, L).

Author: Marcus Scott Okutsu · Clovis, California · 2026-12-03

## 1. Feasibility assessment (highest priority)

- Force target for prototype: 8–15 N residual at 2–4 mm working gap per primary joint (MCP / thumb opposition). Sufficient for fine-motor pinch, object grasp, and residual latching demonstration. Full 15–25 N remains the optimized target.
- Air-gap law and permanent-magnet residual are well-characterized; no exotic materials required.
- Ball-joint geometry can be approximated in prototype with printed sockets + stock steel balls or printed constrained hinges for first build.
- Thermal wall ≤1 °C / ≤10 mW class (prior Neuralink-derived ceiling) is easily met at the low duty of residual hold.
- Attachment: simple flange matching common robot wrist plates (or printed adapter). Optimus-specific mount deferred to optimized version.
- Risk: multi-axis residual coupling at true ball joints. Mitigated in prototype by starting with single-axis hinges and adding one ball joint on thumb only.

**Verdict:** Feasible with catalog parts and desktop 3D printing. First working residual-controlled grasp expected in days to low weeks.

## 2. Net-neutral materials (environmental)

- Skeleton / links / palm: PETG or recycled PLA (widely available, recyclable, low-energy print).
- Magnets: prefer ferrite discs for non-critical joints (abundant, lower embodied energy). NdFeB N42 discs only where force density is required; document recycling path (NdFeB is recyclable).
- Ligaments: silicone or TPU strips (printable or stock tubing) loaded with ferrite powder for prototype. Full magneto-active composite deferred.
- Fasteners: standard stainless or brass screws, nuts (stock).
- Electronics: stock driver boards, no custom PCBs for prototype.
- No adhesives that prevent disassembly. Design for full disassembly and material recovery.

Net residual environmental load is kept near zero by using recyclable polymers, minimal rare-earth, and stock components with existing supply-chain recovery.

## 3. Cost and off-the-shelf emphasis (prototype)

Target prototype cost: under $250 USD for one hand (excluding controller computer).

### Bill of Materials (off-the-shelf / catalog)

| Item | Spec | Qty | Source examples | Est. cost |
|------|------|-----|-----------------|-----------|
| NdFeB disc magnets | Ø10 × 3 mm, N42, Ni coated | 20 | K&J Magnetics, Amazon, AliExpress | $40 |
| Ferrite disc magnets | Ø12 × 3 mm | 12 | Same | $15 |
| Steel balls (ball joints) | Ø8–10 mm | 6 | McMaster, Amazon | $10 |
| PETG filament | 1 kg | 1 | Any | $20 |
| TPU filament or silicone tubing | For ligaments | 1 | Any | $15 |
| M3 screws / nuts / standoffs | Assorted | 1 kit | Amazon | $10 |
| Electromagnet coils (optional) | 12 V, 0.5–1 A class, small | 5 | Adafruit, Amazon | $40 |
| MOSFET driver board | Stock | 1 | Adafruit, Amazon | $15 |
| Current sense / temp sensors | Stock | 1 set | Adafruit | $20 |
| Power supply | 12 V, 5 A | 1 | Amazon | $15 |
| Raspberry Pi Pico or Arduino | Residual controller host | 1 | Any | $10 |
| Printed parts | Palm, fingers, holders | — | Desktop printer | $0 (filament above) |

**Total prototype ≈ $210.** All items available same-day or 2-day shipping from major catalogs. No custom machining.

## 4. Time to production (prototype)

- Day 0–1: Print palm, proximal/middle/distal links, magnet holders (OpenSCAD sources already exist).
- Day 1–2: Assemble magnets, steel balls or hinges, ligament strips.
- Day 2–3: Wire coils/drivers, flash residual controller sketch.
- Day 3–5: Tune residual token, demonstrate grasp + latching under load.

First residual-controlled grasp: **under 1 week** with parts on hand.

## 5. Residual controller (unchanged constitutive)

Token (R, H, G, L). Dual inverse recovers only active current when full token remains above κ. Ligament residual latches hold force. Flatten-and-amplify on large-gap weak cells when G headroom exists. Safety ceiling hard-gated.

## 6. Open for prototype build

- Exact pole orientation on first printed array.
- Measured residual force vs gap on assembled joint.
- Ligament loading (ferrite powder in TPU) hold capacity.

Hardware and residual controller remain co-designed. Constitutive only. No fifth face.
