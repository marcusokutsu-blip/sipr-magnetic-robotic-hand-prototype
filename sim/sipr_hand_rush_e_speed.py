#!/usr/bin/env python3
"""SIPR magnetic hand piano baseline. Not the catalog comparison. No placement term."""
import numpy as np

KEY_DIP = 0.010
KEY_FORCE = 0.8
HOVER = 0.002
WHITE_PITCH = 0.0235
RUSH_BPM = 208
RUSH_RUN_NPS = RUSH_BPM / 60.0 * 8.0
RUSH_REPEAT_NPS = 16.0
RUSH_TRILL_NPS = 20.0

PROTO = dict(name="prototype", mass=0.012, f_peak=18.0, g_ref=0.003, alpha=1.8, tau_coil=0.004, k_return=40.0, f_return=0.0, f_lateral=4.0, power_scale=1.8)
OPT = dict(name="optimized", mass=0.004, f_peak=25.0, g_ref=0.003, alpha=1.6, tau_coil=0.0004, k_return=80.0, f_return=8.0, f_lateral=10.0, power_scale=1.2)

def f_mag(gap, i_frac, cfg):
    g = max(gap, 0.0015)
    raw = cfg["f_peak"] * (cfg["g_ref"] / g) ** cfg["alpha"]
    return min(cfg["f_peak"], raw) * i_frac

def integrate_stroke(cfg, closing):
    x_open = KEY_DIP + HOVER
    x = x_open if closing else 0.0015
    v = 0.0
    i = 0.0 if closing else 1.0
    i_cmd = 1.0 if closing else 0.0
    dt = 2e-5
    t = 0.0
    tau = cfg["tau_coil"]
    m = cfg["mass"]
    while t < 0.5:
        i += (i_cmd - i) * dt / tau
        i = float(np.clip(i, 0.0, 1.0))
        fm = f_mag(x, i if closing else 0.0, cfg)
        f_spring = cfg["k_return"] * (x_open - x)
        f_ret = cfg["f_return"] if not closing else 0.0
        f_key = KEY_FORCE if (closing and x < KEY_DIP and v <= 0.0) else 0.0
        a = (-fm + f_spring + f_ret + f_key) / m
        v += a * dt
        x += v * dt
        t += dt
        if closing and x <= 0.0015:
            return t
        if (not closing) and x >= x_open:
            return t
    return t

def main():
    print("Piano baseline only. Catalog comparison is sipr_hand_catalog_benchmark.py")
    print(f"Rush E densest voice {RUSH_RUN_NPS:.2f} notes/s at {RUSH_BPM} BPM")
    for cfg in (PROTO, OPT):
        t_down = integrate_stroke(cfg, True)
        t_up = integrate_stroke(cfg, False)
        cycle = t_down + t_up
        print(f"=== {cfg['name']} ===")
        print(f"  down {t_down*1e3:.2f} ms  up {t_up*1e3:.2f} ms  repeat {1/cycle:.1f} nps  trill {2/cycle:.1f} nps  run {1/t_down:.1f} nps")

if __name__ == "__main__":
    main()
