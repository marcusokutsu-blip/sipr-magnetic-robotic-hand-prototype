#!/usr/bin/env python3
"""
SIPR magnetic hand — Rush E speed and dexterity benchmark.

Constitutive single-finger dynamics. Not a transcription of the score
and not a claim the hand has played it.

Benchmark (stated, not scored from a MIDI file):
- Full-speed arrangements of Rush E list 207–220 BPM.
- Densest voice taken as 32nd-note motion at 208 BPM
  = 208/60*8 = 27.7 note onsets per second on one line.
- Same-finger repeat bar: 16 notes/s (above published pianist trill mean 10.1).
- Two-finger trill bar: 20 notes/s.
- Six-note chord: onset skew <= 5 ms.
- Piano key dip 10 mm, firm downweight 0.8 N, white-key pitch 23.5 mm.

Author: Marcus Scott Okutsu
Date: 2026-12-03
"""

import numpy as np

KEY_DIP = 0.010
KEY_FORCE = 0.8
HOVER = 0.002
WHITE_PITCH = 0.0235
RUSH_BPM = 208
RUSH_RUN_NPS = RUSH_BPM / 60.0 * 8.0  # 27.733
RUSH_REPEAT_NPS = 16.0
RUSH_TRILL_NPS = 20.0
RUSH_CHORD_SKEW = 0.005
HUMAN_TRILL_NPS = 10.1

PROTO = dict(
    name="prototype",
    mass=0.012,
    f_peak=18.0,
    g_ref=0.003,
    alpha=1.8,
    tau_coil=0.004,
    k_return=40.0,
    f_return=0.0,
    f_lateral=4.0,
    place_err=0.002,
    power_scale=1.8,
)

OPT = dict(
    name="optimized",
    mass=0.004,
    f_peak=25.0,
    g_ref=0.003,
    alpha=1.6,
    tau_coil=0.0004,
    k_return=80.0,
    f_return=8.0,
    f_lateral=10.0,
    place_err=0.0005,
    power_scale=1.2,
)


def f_mag(gap, i_frac, cfg):
    g = max(gap, 0.0015)
    raw = cfg["f_peak"] * (cfg["g_ref"] / g) ** cfg["alpha"]
    return min(cfg["f_peak"], raw) * i_frac


def integrate_stroke(cfg, closing):
    """Return stroke time (s). gap velocity is positive when opening."""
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
        f_net = -fm + f_spring + f_ret + f_key
        a = f_net / m
        v += a * dt
        x += v * dt
        t += dt
        if closing and x <= 0.0015:
            return t
        if (not closing) and x >= x_open:
            return t
    return t


def lateral_hop(cfg):
    """Time to slide one white-key pitch under constant lateral residual."""
    m = cfg["mass"]
    f = cfg["f_lateral"]
    a = f / m
    half = WHITE_PITCH / 2.0
    return 2.0 * np.sqrt(half / a)


def bench(cfg):
    t_down = integrate_stroke(cfg, True)
    t_up = integrate_stroke(cfg, False)
    t_cycle = t_down + t_up
    duty = t_down / t_cycle
    power_repeat = cfg["power_scale"] * duty
    power_run = 5.0 * cfg["power_scale"] * min(1.0, t_down * (RUSH_RUN_NPS / 5.0))
    return dict(
        t_down_ms=t_down * 1e3,
        t_up_ms=t_up * 1e3,
        t_cycle_ms=t_cycle * 1e3,
        repeat_nps=1.0 / t_cycle,
        trill_nps=2.0 / t_cycle,
        run_nps=1.0 / t_down,
        hop_ms=lateral_hop(cfg) * 1e3,
        chord_skew_ms=cfg["tau_coil"] * 1e3,
        place_err_mm=cfg["place_err"] * 1e3,
        power_repeat_w=power_repeat,
        power_run_w=power_run,
    )


def verdict(value, bar, higher_is_better=True):
    ok = value >= bar if higher_is_better else value <= bar
    return "PASS" if ok else "FAIL"


def main():
    print("Rush E speed bar")
    print(f"  BPM basis: {RUSH_BPM} (full-speed arrangements list 207-220)")
    print(f"  Densest voice (32nds): {RUSH_RUN_NPS:.2f} notes/s")
    print(f"  Same-finger repeat bar: {RUSH_REPEAT_NPS:.1f} notes/s")
    print(f"  Two-finger trill bar: {RUSH_TRILL_NPS:.1f} notes/s")
    print(f"  Human trill mean (reference): {HUMAN_TRILL_NPS:.1f} notes/s")
    print(f"  Chord skew bar: {RUSH_CHORD_SKEW*1e3:.1f} ms")
    print(f"  Key dip {KEY_DIP*1e3:.0f} mm, key force {KEY_FORCE:.1f} N, hover {HOVER*1e3:.0f} mm")
    print()
    rows = []
    for cfg in (PROTO, OPT):
        r = bench(cfg)
        rows.append(r)
        print(f"=== {cfg['name']} ===")
        print(f"  down {r['t_down_ms']:.2f} ms   up {r['t_up_ms']:.2f} ms   cycle {r['t_cycle_ms']:.2f} ms")
        print(f"  same-finger repeat {r['repeat_nps']:.1f} nps   [{verdict(r['repeat_nps'], RUSH_REPEAT_NPS)} vs {RUSH_REPEAT_NPS:.0f}]")
        print(f"  two-finger trill   {r['trill_nps']:.1f} nps   [{verdict(r['trill_nps'], RUSH_TRILL_NPS)} vs {RUSH_TRILL_NPS:.0f}]")
        print(f"  five-finger run    {r['run_nps']:.1f} nps   [{verdict(r['run_nps'], RUSH_RUN_NPS)} vs {RUSH_RUN_NPS:.1f}]")
        print(f"  adjacent-key hop   {r['hop_ms']:.2f} ms")
        print(f"  chord skew         {r['chord_skew_ms']:.2f} ms   [{verdict(r['chord_skew_ms'], 5.0, False)} vs 5]")
        print(f"  placement error    {r['place_err_mm']:.1f} mm")
        print(f"  power, one-finger repeat {r['power_repeat_w']:.2f} W")
        print(f"  power, five-finger Rush E run {r['power_run_w']:.2f} W")
        print()


if __name__ == "__main__":
    main()
