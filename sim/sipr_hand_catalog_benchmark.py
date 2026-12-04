#!/usr/bin/env python3
"""Catalog-matched joint benchmark. Sandbox. No placement term.

Prototype is the opening-gap hand. Optimized is the constant 3 mm gap
with the opposite-polarity ligament lock on the same coil.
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
OPT = dict(name="optimized", mass=0.055, com=0.050, f_peak=36.0, arm=0.025, tau_coil=0.0004, tau_poly=0.020, k_return=80.0, thumb_peak=54.0, thumb_mass=0.070)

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
    theta = omega = current = t = peak = 0.0
    dt = 2e-5
    while t < 2.0 and theta < theta_max:
        current += (1.0 - current) * dt / cfg["tau_coil"]
        tau = current * f_mag(gap_of(theta, theta_max), cfg) * R_M - k_theta * theta
        omega += (tau / inertia) * dt
        theta += omega * dt
        t += dt
        peak = max(peak, float(np.rad2deg(omega)))
        if omega < 0.0 and t > 0.01:
            break
    return dict(time_s=t, avg_dps=travel_deg / t, peak_dps=peak, reached=theta >= theta_max * 0.999)

def tip_force(cfg, travel_deg, at_deg):
    theta_max = np.deg2rad(travel_deg)
    g = gap_of(np.deg2rad(at_deg), theta_max)
    return f_mag(g, cfg) * R_M / L_TIP

def sweep_constant_gap(cfg, arm, travel_deg, force=None, mass=None):
    force = cfg["f_peak"] if force is None else force
    mass = cfg["mass"] if mass is None else mass
    theta_max = np.deg2rad(travel_deg)
    inertia = mass * cfg["com"] ** 2
    k_theta = cfg["k_return"] * arm ** 2
    theta = omega = current = t = peak = 0.0
    dt = 2e-5
    while t < 2.0 and theta < theta_max:
        current += (1.0 - current) * dt / cfg["tau_coil"]
        tau = current * force * arm - k_theta * theta
        omega += (tau / inertia) * dt
        theta += omega * dt
        t += dt
        peak = max(peak, float(np.rad2deg(omega)))
        if omega < 0.0 and t > 0.01:
            break
    return dict(time_s=t, avg_dps=travel_deg / t, peak_dps=peak)

def lock_time(cfg):
    x = current = t = 0.0
    dt = 2e-5
    while t < 0.5 and x < 0.80:
        current += (1.0 - current) * dt / cfg["tau_coil"]
        x += (current - x) * dt / cfg["tau_poly"]
        t += dt
    return t

def mark(value, bar):
    return "above" if value >= bar else "below"

def main():
    print("Catalog-matched tests. Sandbox. No placement term.")
    flex = sweep(PROTO, FLEX_DEG)
    lateral = sweep(PROTO, THUMB_LAT_DEG)
    print("=== prototype opening gap ===")
    print(f"  flexion avg {flex['avg_dps']:.0f} deg/s peak {flex['peak_dps']:.0f} time {flex['time_s']*1e3:.1f} ms")
    print(f"    vs 260 deg/s: {mark(flex['avg_dps'], INSPIRE_FINGER_DPS)}  vs Shadow 160 peak: {mark(flex['peak_dps'], SHADOW_DISTAL_DPS)}  vs DEX-EE 180 peak: {mark(flex['peak_dps'], DEXEE_DPS)}")
    print(f"  thumb lateral avg {lateral['avg_dps']:.0f} deg/s time {lateral['time_s']*1e3:.1f} ms  vs 107: {mark(lateral['avg_dps'], INSPIRE_THUMB_LAT_DPS)}")
    print(f"  thumb flexion same as finger, vs 70: {mark(flex['avg_dps'], INSPIRE_THUMB_FLEX_DPS)}")
    print(f"  close {flex['time_s']*1e3:.1f} ms vs 0.8 s: {'faster' if flex['time_s'] < INSPIRE_CLOSE_S else 'slower'}")
    tips = [tip_force(PROTO, FLEX_DEG, a) for a in (0.0, 45.0, 90.0)]
    print(f"  tip open {tips[0]:.2f} mid {tips[1]:.2f} closed {tips[2]:.2f} N")
    print(f"    vs 10 N {mark(tips[2], INSPIRE_FINGER_N)}  vs 15 N {mark(tips[2], INSPIRE_THUMB_N)}  vs 8 N {mark(tips[2], DEXEE_N)}")
    finger = sweep_constant_gap(OPT, OPT["arm"], FLEX_DEG)
    thumb = sweep_constant_gap(OPT, OPT["arm"], FLEX_DEG, force=OPT["thumb_peak"], mass=OPT["thumb_mass"])
    lat = sweep_constant_gap(OPT, OPT["arm"], THUMB_LAT_DEG, force=OPT["thumb_peak"], mass=OPT["thumb_mass"])
    locked = lock_time(OPT)
    close = max(finger["time_s"], thumb["time_s"], locked)
    tip_f = OPT["f_peak"] * OPT["arm"] / L_TIP
    tip_t = OPT["thumb_peak"] * OPT["arm"] / L_TIP
    print("=== optimized constant gap, opposite-polarity lock ===")
    print(f"  flexion avg {finger['avg_dps']:.0f} deg/s peak {finger['peak_dps']:.0f} time {finger['time_s']*1e3:.1f} ms")
    print(f"    vs 260 deg/s: {mark(finger['avg_dps'], INSPIRE_FINGER_DPS)}")
    print(f"  thumb flexion avg {thumb['avg_dps']:.0f} deg/s time {thumb['time_s']*1e3:.1f} ms  vs 70: {mark(thumb['avg_dps'], INSPIRE_THUMB_FLEX_DPS)}")
    print(f"  thumb lateral avg {lat['avg_dps']:.0f} deg/s time {lat['time_s']*1e3:.1f} ms  vs 107: {mark(lat['avg_dps'], INSPIRE_THUMB_LAT_DPS)}")
    print(f"  ligament lock {locked*1e3:.1f} ms")
    print(f"  hand close {close*1e3:.1f} ms vs 0.8 s: {'faster' if close < INSPIRE_CLOSE_S else 'slower'}")
    print(f"  tip finger {tip_f:.2f} N flat  thumb {tip_t:.2f} N flat")
    print(f"    vs 10 N {mark(tip_f, INSPIRE_FINGER_N)}  vs 15 N {mark(tip_t, INSPIRE_THUMB_N)}  vs 8 N {mark(tip_f, DEXEE_N)}")

if __name__ == "__main__":
    main()
