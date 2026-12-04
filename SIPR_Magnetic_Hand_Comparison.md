# SIPR Magnetic Hand — Comparison with Other Robotic Hands

Locked 3 December 2026

Author. Marcus Scott Okutsu · Independent researcher · Clovis, California

The SIPR columns are sandbox simulations and design targets. The hand has not been built and has not been measured. Other columns are published specifications of existing hands. Different tests are not ranked against each other.

## What is being compared

| | SIPR magnetic hand | The others |
|---|---|---|
| Status | Unbuilt. Point-mass simulation and a parts list | Shipping research or commercial hardware |
| Speed figure | Time to move a 10 mm piano key in simulation | Published joint speed or full-hand close time |
| Force figure | Design target and air-gap model | Catalog fingertip or pull-out force |
| Placement | Assumed printed slop, not measured | Catalog repeatability where the maker publishes one |

A 10 mm key stroke in 14.9 ms is not a 90 degree finger sweep. Converting that stroke to about 30 degrees would imply a very high angular rate. That conversion is illustrative only. It is not a measured joint speed and it is not a win over Shadow's 160 deg/s or Inspire's 260 deg/s.

## Published hands

| Hand | What it is | Force | Speed | Placement | Mass | Price |
|---|---|---|---|---|---|---|
| Inspire RH56DFX | 5 digits, 12 joints, 6 actuated DOF, linkage, self-locking | Finger 10 N, thumb 15 N | Four-finger flexion 260 deg/s. Close time not listed | ±0.2 mm repeatability | 540 g | $10,500 |
| Inspire RH56E2 | Same layout, tactile | Finger 28 N, thumb 30 N | Flexion >200 deg/s. Hand close 0.8 s | ±0.2 mm | 790 g ±10 g | $10,530 |
| Inspire RH56F1 | Same layout, tactile | Finger ≥10 N, thumb ≥15 N | Flexion >107 deg/s. Hand close ≤0.8 s | ±0.2 mm | 630 g ±10 g | Quote |
| Shadow Dexterous Hand | 5 digits, 20 actuated DOF, 24 joints, tendon, motors in the forearm | Fingertip force in newtons not in the spec pages used here. Tendon-load resolution about 30 mN | Distal finger up to 160 deg/s. Base abduction up to 200 deg/s. Indicative, factory tuning | Not stated as a mm repeatability in those pages | Often listed near 4.3 kg with the actuator pack | Quote. Commonly cited well above the Inspire and Allegro prices |
| Shadow DEX-EE | Different product. Tendon finger module, not the Dexterous Hand | At least 8 N at the fingertip | Up to 180 deg/s per joint | Joint sensing 0.022 deg | 1.2 kg per finger. 4.1 kg for a 3-finger hand | Quote |
| LEAP Hand | 4 digits, 16 DOF, Dynamixel, open source (Shaw, Agarwal, Pathak, RSS 2023) | Pull-out reported at 19.5 N in writeups of that paper. Not a catalog fingertip rating | Not published as a joint speed | Joint-angle error reported in the paper. No mm repeatability used here | 595 g in the paper | Under $2,000. Assembly a few hours |
| Allegro Hand | 4 digits, 16 active DOF, direct drive | Not taken from a primary datasheet here | Not taken from a primary datasheet here | V5 Sense adds fingertip pressure channels | About 1.1–1.2 kg in retailer comparisons | About $13,000 at a 2026 retailer listing |
| Tesla Optimus hand | Tendon, actuators moved toward the forearm in published patents | Not published | Not published | Not published | Not published as a hand mass | Not a separate product. Gen 2 was shown at 11 DOF. A 22 DOF hand was announced in 2024. A 2026 patent layout was publicly described as already changed and as a design that did not work |

Sources. Inspire figures are the maker's product-page numbers as compiled in the Robotics Center Inspire guide (updated 18 October 2026). Shadow joint speeds are from the Shadow teleoperation technical specification. Shadow DEX-EE force and speed are from the Shadow DEX-EE technical specification, and that row is a different machine. LEAP identity, cost, and assembly are from the project site; the 595 g and 19.5 N figures are the RSS 2023 paper as reported by secondary summaries. Allegro price is a retailer listing, not a Wonik quote. Optimus DOF counts are public disclosures and patents, not a measured hand.

## SIPR sandbox column

| Check | Prototype simulation | Optimized simulation | Against the published hands |
|---|---|---|---|
| Status | Not built | Not built | Every other row is hardware |
| Actuation | Magnets in the hand. No tendons through the wrist. Passive TPU return | Same, with active return | Inspire is linkage and self-locks. Shadow and the Optimus patents are tendon. LEAP and Allegro are servo |
| Force | Design target 8–15 N at 2–4 mm. Model peak 18 N at 3 mm | Design target 15–25 N. Model peak 25 N | Inside the Inspire DFX band (10–15 N). Below the RH56E2 band (28–30 N). Near the LEAP pull-out report (19.5 N) only as a number, not as the same test |
| Key down, 10 mm | 14.9 ms | 5.3 ms | Not the same test as a full flexion. Inspire's full close is 0.8 s on the E2/F1 sheets |
| Key up | 27.2 ms, passive | 3.1 ms, active | Return is the prototype's slow leg. No published hand in this table is scored on a 10 mm piano release |
| Same-finger repeat | 23.8 notes/s | 118.8 notes/s | No maker above publishes a notes-per-second piano score |
| Five-finger pipelined run | 67.1 notes/s, if the next finger is already hovering | 188 notes/s | Same caveat |
| Placement | Assumed ±2 mm. Fails a 1 mm black-key budget | Assumed ±0.5 mm | Inspire publishes ±0.2 mm on built hands. The SIPR number is an assumption |
| Hold power | Ligament latch. Piano-run model under 1 W | Under 1 W | Inspire self-locks and can hold with the motor off. Shadow tendon holds are a continuous-current problem. Not measured here |
| Parts cost | About $210 in catalog parts, excluding a controller computer | Not costed. Custom arrays and molded links | A parts pile is not a $10,500 product. LEAP is the closest built comparison on cost, and it is still a finished 16 DOF hand |
| Sensing | None in the prototype BOM | None specified | Inspire E2/F1, Shadow, and Allegro V5 Sense ship force or tactile channels. This design does not, yet |
| Dexterity count | Not locked. Prototype plan is single-axis hinges plus one thumb ball | Ball joints intended at MCP and thumb | Shadow 20 actuated DOF and Allegro/LEAP 16 DOF are real joint counts. This design has not earned a DOF claim |

## Reading

On a sandbox piano stroke, the magnetic finger is fast enough for the Rush E note-rate bar, and the parts list is cheap. That does not make it a faster or more dexterous hand than Inspire, Shadow, LEAP, or Allegro.

Those hands exist. They publish repeatability, joint range, and in several cases fingertip force, on hardware. This hand publishes a simulation. The prototype loses on the only dexterity number that can be compared in millimeters: Inspire's ±0.2 mm against an assumed ±2 mm of printed slop.

The design difference worth keeping is architectural, not a leaderboard. Force is made at the joint by the magnet gap, the hold is booked in the ligament residual, and no tendon crosses the wrist. Whether that is faster, quieter, or more repeatable than a self-locking linkage or a forearm tendon pack is a bench measurement that has not been done.

Constitutive only. No fifth face. No claim of superiority until the same stroke, the same repeatability test, and the same load are run on hardware.
