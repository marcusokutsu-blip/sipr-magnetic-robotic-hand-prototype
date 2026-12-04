#!/usr/bin/env python3
"""
SIPR magnetic hand — catalog-matched joint benchmark.

Same quantities the published hands list. Not a piano test.
No placement, repeatability, or printed-slop term. Those are not simulated.

Matched tests
- Four-finger flexion over 0-90 deg, the Shadow distal range.
  Inspire quotes 260 deg/s and does not publish the angle that rate is
  measured across, so 90 deg is the declared match.
- Thumb lateral over 65 deg, Inspire's published range.
- Hand close time: fingers move together. Inspire E2/F1 list 0.8 s.
- Fingertip force: torque at the joint divided by a 90 mm fingertip lever.
  Compared with Inspire 10 N finger / 15 N thumb and DEX-EE at least 8 N.

Sandbox dynamics. Not a measured hand.

Author: Marcus Scott Okutsu
Date: 2026-12-03
"""

import numpy as np

G_CLOSED = 0.003
R_M = 0.015
L_TIP = 0.090
FLEX_DEG = 90.0
THUMB_LAT_DEG = 65.0

INSPIRE_FINGER_DPS = 260.0
INSPIRE_THUMB_FLEX_DPS = 70.0
INSPIRE_THUMB_LAT_DPS = 107.0
INSPIRE_CLOSE_S = 0.8
INSPIRE_FINGER_N = 10.0
INSPIRE_THUMB_N = 15.0
SHADOW_DISTAL_DPS = 160.0
DEXEE_DPS = 180.0
DEXEE_N = 8.0

PROTO = dict(name="prototype", mass=0.040, com=0.050, f_peak=18.0, alpha=1.8, tau_coil=0.004, k_return=40.0, f_return=0.0)
OPT = dict(name="optimized", mass=0.015, com=0.050, f_peak=25.0, alpha=1.6, tau_coil=0.0004, k_return=80.0, f_return=8.0)


def f_mag(gap, cfg):
    g = max(gap, 0.0015)
    raw = cfg["f_peak"] * (G_CLOSED / g) ** cfg["alpha"]
    return min(cfg["f_peak"], raw)


def gap_of(theta, theta_max):
    return G_CLOSED + R_M * (theta_max - theta)


def sweep(cfg, travel_deg):
    theta_max = np.deg2rad(travel_deg)
    inertia = cfg["mass"] * cfg["com"] ** 2
    k_theta = cfg["k_return"] * R_M ** 2
    theta = 0.0
    omega = 0.0
    current = 0.0
    dt = 2e-5
    t = 0.0
    peak_dps = 0.0
    while t < 2.0 and theta < theta_max:
        current += (1.0 - current) * dt / cfg["tau_coil"]
        g = gap_of(theta, theta_max)
        tau = current * f_mag(g, cfg) * R_M - k_theta * theta
        omega += (tau / inertia) * dt
        theta += omega * dt
        t += dt
        peak_dps = max(peak_dps, float(np.rad2deg(omega)))
        if omega < 0.0 and t > 0.01:
            break
    reached = theta >= theta_max * 0.999
    avg = travel_deg / t if t > 0 else 0.0
    return dict(time_s=t, avg_dps=avg, peak_dps=peak_dps, reached=reached)


def tip_force(cfg, travel_deg, at_deg):
    theta_max = np.deg2rad(travel_deg)
    theta = np.deg2rad(at_deg)
    g = gap_of(theta, theta_max)
    return f_mag(g, cfg) * R_M / L_TIP


def bench(cfg):
    flex = sweep(cfg, FLEX_DEG)
    lateral = sweep(cfg, THUMB_LAT_DEG)
    return dict(
        flex_avg=flex["avg_dps"], flex_peak=flex["peak_dps"], flex_s=flex["time_s"],
        lat_avg=lateral["avg_dps"], lat_s=lateral["time_s"], close_s=flex["time_s"],
        tip_closed=tip_force(cfg, FLEX_DEG, FLEX_DEG),
        tip_mid=tip_force(cfg, FLEX_DEG, FLEX_DEG / 2.0),
        tip_open=tip_force(cfg, FLEX_DEG, 0.0),
        flex_reached=flex["reached"],
    )


def mark(value, bar):
    return "above" if value >= bar else "below"


def main():
    print("Catalog-matched tests. Sandbox. No placement term.")
    print(f"Flexion travel {FLEX_DEG:.0f} deg. Thumb lateral {THUMB_LAT_DEG:.0f} deg.")
    print(f"Magnet radius {R_M*1e3:.0f} mm. Fingertip lever {L_TIP*1e3:.0f} mm.")
    print()
    for cfg in (PROTO, OPT):
        r = bench(cfg)
        print(f"=== {cfg['name']} ===")
        print(f"  four-finger flexion  avg {r['flex_avg']:.0f} deg/s  peak {r['flex_peak']:.0f} deg/s  time {r['flex_s']*1e3:.1f} ms")
        print(f"    vs Inspire 260 deg/s: {mark(r['flex_avg'], INSPIRE_FINGER_DPS)} on the average")
        print(f"    vs Shadow distal 160 deg/s: {mark(r['flex_peak'], SHADOW_DISTAL_DPS)} on the peak")
        print(f"    vs DEX-EE 180 deg/s: {mark(r['flex_peak'], DEXEE_DPS)} on the peak")
        print(f"  thumb lateral        avg {r['lat_avg']:.0f} deg/s  time {r['lat_s']*1e3:.1f} ms")
        print(f"    vs Inspire thumb lateral 107 deg/s: {mark(r['lat_avg'], INSPIRE_THUMB_LAT_DPS)}")
        print(f"  thumb flexion        same joint as the finger, so {r['flex_avg']:.0f} deg/s average")
        print(f"    vs Inspire thumb flexion 70 deg/s: {mark(r['flex_avg'], INSPIRE_THUMB_FLEX_DPS)}")
        print(f"  hand close           {r['close_s']*1e3:.1f} ms")
        print(f"    vs Inspire E2/F1 0.8 s: {'faster' if r['close_s'] < INSPIRE_CLOSE_S else 'slower'}")
        print(f"  fingertip force      open {r['tip_open']:.2f} N  mid {r['tip_mid']:.2f} N  closed {r['tip_closed']:.2f} N")
        print(f"    vs Inspire finger 10 N: {mark(r['tip_closed'], INSPIRE_FINGER_N)}")
        print(f"    vs Inspire thumb 15 N: {mark(r['tip_closed'], INSPIRE_THUMB_N)}")
        print(f"    vs DEX-EE at least 8 N: {mark(r['tip_closed'], DEXEE_N)}")
        print()


if __name__ == "__main__":
    main()
