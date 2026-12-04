# SIPR Magnetic Hand — Comparison on the Published Tests

Locked 3 December 2026

Author. Marcus Scott Okutsu · Independent researcher · Clovis, California

The piano stroke is an internal baseline. It is not this comparison.

This file runs the quantities the other hands publish: flexion speed in degrees per second, thumb lateral speed, hand-close time, and fingertip force in newtons. Repeatability is not listed. Their ±0.2 mm is a measurement of a built hand. A simulated placement error would be an assumption, so it is not here.

SIPR numbers are sandbox outputs of `sim/sipr_hand_catalog_benchmark.py`. The hand has not been built.

## The matched tests

| Test | What is swept | Published bar |
|---|---|---|
| Four-finger flexion | Unloaded 0° to 90°. Shadow publishes that distal range. Inspire quotes 260°/s and does not publish the angle, so 90° is the declared match. | Inspire RH56DFX 260°/s. Shadow distal maximum 160°/s. DEX-EE up to 180°/s. |
| Thumb lateral | Unloaded 0° to 65°, Inspire's published range. | Inspire 107°/s |
| Thumb flexion | Same joint model over 0° to 90°. | Inspire 70°/s |
| Hand close | Four fingers and the thumb flex together. For the optimized hand the close waits on the ligament lock as well. | Inspire RH56E2 0.8 s, RH56F1 ≤ 0.8 s. DFX does not list it. |
| Fingertip force | Static. Joint torque divided by a 90 mm lever. Reported at open, mid, and closed. | Inspire finger 10 N, thumb 15 N. DEX-EE at least 8 N. |

Model, declared so the degree and newton numbers exist. Prototype: magnet line 15 mm from the hinge, gap 3 mm only at full close and opening with the angle, 40 g, peak 18 N, coil lag 4 ms. Optimized: cam holds the gap at 3 mm, arm 25 mm, finger array 36 N, thumb array 54 N, coil lag 0.4 ms, opposite-polarity ligament on that same coil. No placement term.

Inspire's 260°/s is a rated speed. The number set next to it is the average over the whole 90° sweep, 90° divided by the sweep time. Peak speed during the snap is reported beside it and is not used as the win.

## Results

| Test | Bar | Prototype | Optimized |
|---|---|---|---|
| Four-finger flexion, average | 260°/s | 384°/s, 234 ms | 4011°/s, 22.4 ms |
| Four-finger flexion, peak | Shadow 160°/s, DEX-EE 180°/s | 1712°/s | 8031°/s |
| Thumb lateral, average over 65° | 107°/s | 445°/s, 146 ms | 3697°/s, 17.6 ms |
| Thumb flexion, average | 70°/s | 384°/s | 4356°/s, 20.7 ms |
| Hand close | 0.8 s | 234 ms | 32.6 ms, set by the ligament |
| Fingertip force, open | — | 0.06 N | 10.0 N finger, 15.0 N thumb |
| Fingertip force, mid-stroke | — | 0.17 N | 10.0 N finger, 15.0 N thumb |
| Fingertip force, closed | 10 N finger, 15 N thumb, 8 N DEX-EE | 3.00 N | 10.0 N finger, 15.0 N thumb |

## Reading

On the speed tests, both sandbox columns are faster than the published ratings. The prototype average is 384°/s against Inspire's 260°/s. The optimized average is 4011°/s, because the gap stays closed and the coil is 0.4 ms. The peak is not the comparison number.

On force, the prototype still loses. It is 3.0 N at full close and 0.17 N at mid-stroke. The optimized hand meets the catalog bars across the whole stroke: 10.0 N at the finger and 15.0 N at the thumb, open, mid, and closed. The grasp is not closed when the finger arrives. The ligament reaches the pocket at 32.6 ms, and that is the hand-close time, still under the 0.8 s bar.

The optimized column is that constant-gap hand, not the earlier 25 N opening-gap sketch. The arm table below is how 25 mm and 36 N were chosen. Its degree-per-second column used the prototype coil, so it is slower than the booked optimized driver.

The earlier 8–15 N figure was magnet-gap residual, not fingertip force. It is not used here.

No repeatability row. Nothing in the model measures millimeters of placement.

## Strength path

Speed and strength are different jobs. A piano key is about 0.8 N, so the baseline hand already has the newtons for that and speed is the constraint there. A catalog grasp rating is 8–15 N at the fingertip. The opening-gap prototype is short of that through the stroke. The optimized column is the hand that was built, in the model, to meet it.

Adding magnets to the opening-gap joint does not close the gap. At mid-stroke the 15 mm arm has opened the gap to 14.8 mm, and the force is 0.057 of the closed peak. Holding 10 N there would require a closed peak of about 1059 N. That is not a finger.

The joint has to keep the magnet faces inside the strong band while the phalanx swings. A scroll or cam that holds a 3 mm gap across 90° makes fingertip force flat: torque is peak force times arm, divided by the same 90 mm lever. Mass in the model grows with the array (25 g of link, 15 g of magnets at 18 N).

| Arm | Gap force for 10 N | Gap force for 15 N | Finger average | Thumb average |
|---|---|---|---|---|
| 15 mm | 60 N | 90 N | 3074°/s, 29 ms | 3237°/s |
| 20 mm | 45 N | 67.5 N | 3326°/s, 27 ms | 3543°/s |
| 25 mm | 36 N | 54 N | 3513°/s, 26 ms | 3778°/s |
| 30 mm | 30 N | 45 N | 3659°/s, 25 ms | 3965°/s |

A 25 mm arm and 36 N held at 3 mm clears the 10 N finger bar. The thumb needs 54 N on that same arm to clear 15 N. Both stay far above 260°/s. Thirty-six newtons at 3 mm is about twice the prototype peak. The optimized hand books that array, the constant gap, and an opposite-polarity hard-magnetic ligament on the same coil. The filler sits in a side pocket, not in the force gap.

Constitutive only. No fifth face. Not a measured hand, and not a claim over a hand that has been built.
