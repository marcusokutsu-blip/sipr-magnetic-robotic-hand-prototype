# SIPR Magnetic Robotic Hand — Optimized Version

Removes the off-the-shelf constraint and the opening-gap limit once the prototype has validated residual dynamics.

Author: Marcus Scott Okutsu · Clovis, California · 2026-12-03

## Changes from prototype

- Custom NdFeB arrays sized for a flat catalog fingertip force, not stock discs.
- A cam or scroll that holds the magnet faces at 3 mm while the phalanx swings 90°. The working gap does not open with the joint.
- Hard-magnetic elastomer ligament, programmed to the opposite polarity of the muscle magnets. Same coil current closes the joint and drives the ligament into a side lock. The filler does not enter the force gap.
- Injection-molded or multi-jet-fusion polymer links.
- Integrated flex-circuit driver per joint.
- Ball-and-socket on the MCP joints and the thumb.
- Optimus-wrist mount as a first-class interface.
- Shared thermal G across the palm, one residual token per joint.

## Why the filler is not in the force gap

Opposite polarity in the same field moves the opposite way. That is what lets one current do both jobs. If that opposite-polarity polymer were pushed into the flux gap, it would fight the muscle magnets and the fingertip force would fall. The lock is a mechanical pocket beside the 3 mm gap. The polymer carries a wedge in. The pocket holds the wedge after the current is shed. Reverse current pulls the wedge out and opens the joint.

A soft-iron silicone would not do this. It follows field strength, not polarity, so it would be pulled the same way as a pole piece. The ligament has to be a hard-magnetic elastomer, magnetized in a fixture before it is installed, opposite the muscle stack.

## Catalog force this is sized for

Lever is 90 mm. Gap is held at 3 mm. This is the optimized column in SIPR_Magnetic_Hand_Comparison.md.

| Joint | Arm | Gap force held at 3 mm | Fingertip force, flat across the stroke |
|---|---|---|---|
| Finger | 25 mm | 36 N | 10 N |
| Thumb | 25 mm | 54 N | 15 N |

Thirty-six newtons is about twice the prototype peak. The array is larger. The speed bar is not given back: the same model still clears 260°/s.

## Same current, both motions

One coil. Close command is positive current. Muscle stack attracts. Ligament, opposite polarity, advances into the pocket.

Sandbox timing with the 0.4 ms coil and a 20 ms polymer. Finger flexion, 36 N at 25 mm, 55 g: 22.4 ms, 4011°/s average. Thumb flexion, 54 N, 70 g: 20.7 ms. Thumb lateral over 65°: 17.6 ms. The filler reaches 80% of the pocket at 32.6 ms. That lock is the hand-close time. Fingertip force is already 10.0 N on the finger and 15.0 N on the thumb while the wedge is still seating, and it is flat from open to closed. Current then sheds to zero. The pocket keeps the wedge. Reverse current retracts the filler in about 8 ms.

The two motions start together. They do not finish in the same millisecond. The polymer is the slow leg.

## Residual booking

Token (R, H, G, L). The polymer is L, the ligament residual, not a new term. Opposite polarity is the sign already inside the dual inverse, not a fifth map. After the wedge is booked, the inverse sheds current and H stays low. Reverse current is the release, and it is the same coil.

No fifth face. Constitutive only. Not a measured hand.

## Production

- Tooling amortized after the first 50 units.
- Assembly drops from days to hours: snap-fit holders, ligaments magnetized and loaded before they are fitted.
- The residual controller is the same layer. Calibration constants change.
- Recyclable polymer structure. NdFeB in the arrays and in the elastomer is recovered, not mixed into the link scrap.

Prototype stays the off-the-shelf gate. It does not carry this ligament. The optimized hand is the production target after a measured residual curve confirms the constant gap and the latch.
