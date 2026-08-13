"""Cumulative reaction energy profile with transition-state arcs.

Demo data only (not from any real system). Levels are CUMULATIVE energies;
TS barriers are drawn as parabolic arcs between adjacent levels.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np
import matplotlib.pyplot as plt
from figstyle import font_label, font_tick, font_legend, save, clean_axes

# ── Demo data: cumulative energies (eV) per system ──
STEPS = ["*", "A*", "AB*", "TS", "B*", "prod"]
SYSTEMS = {
    "M1/MO$_2$": {"E": [0.0, -0.85, -1.30, None, -1.95, -1.60], "Ea": 0.75, "c": "#5B7FC7"},
    "M2/MO$_2$": {"E": [0.0, -0.55, -0.90, None, -1.40, -1.10], "Ea": 1.10, "c": "#D4758B"},
    "M3/MO$_2$": {"E": [0.0, -1.10, -1.75, None, -2.30, -2.05], "Ea": 0.45, "c": "#4EA8A6"},
}
HW = 0.167  # half-width of each level bar

fig, ax = plt.subplots(figsize=(8, 5.5))

for name, d in SYSTEMS.items():
    xs = [i for i, e in enumerate(d["E"]) if e is not None]
    es = [e for e in d["E"] if e is not None]
    # level bars
    for x, e in zip(xs, es):
        ax.hlines(e, x - HW, x + HW, color=d["c"], lw=3.2, zorder=3)
    # dashed connectors
    for (x0, e0), (x1, e1) in zip(list(zip(xs, es))[:-1], list(zip(xs, es))[1:]):
        if x1 - x0 == 1:
            ax.plot([x0 + HW, x1 - HW], [e0, e1], ls=(0, (6, 4)),
                    color=d["c"], lw=1.4, alpha=0.45, zorder=2)
    # TS arc between AB* (idx2) and B* (idx4) through barrier apex at idx3
    x0, y0, x2, y2 = 2, d["E"][2], 4, d["E"][4]
    ts_y = y0 + d["Ea"]
    coef = np.polyfit([x0 + HW, 3, x2 - HW], [y0, ts_y, y2], 2)
    arc_x = np.linspace(x0 + HW, x2 - HW, 120)
    ax.plot(arc_x, np.polyval(coef, arc_x), color=d["c"], lw=2.25,
            alpha=0.85, zorder=2, label=name)
    ax.plot(3, ts_y, marker="x", ms=9, mew=2.4, color=d["c"], zorder=4)

ax.set_xticks(range(len(STEPS)))
ax.set_xticklabels(STEPS, fontproperties=font_tick)
ax.set_ylabel("Relative energy (eV)", fontproperties=font_label)
for lbl in ax.get_yticklabels():
    lbl.set_fontproperties(font_tick)
ax.legend(prop=font_legend, frameon=False, loc="upper right")
clean_axes(ax)
save(fig, "energy_profile_demo", outdir=os.path.join(os.path.dirname(__file__), "..", "assets"))
