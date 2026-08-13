"""Grouped bar chart comparing two quantities across a dopant series.

Demo data only. Shows value labels, group coloring, and zero baseline.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np
import matplotlib.pyplot as plt
from figstyle import COLOR_3D, COLOR_LN, font_label, font_tick, font_legend, font_val, save, clean_axes

elems = ["Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn"]
rng = np.random.default_rng(7)
e_ads = rng.uniform(-2.2, -0.4, len(elems)).round(2)
e_vac = rng.uniform(0.3, 2.4, len(elems)).round(2)

x = np.arange(len(elems))
w = 0.38

fig, ax = plt.subplots(figsize=(9, 4.8))
b1 = ax.bar(x - w / 2, e_ads, w, color=COLOR_3D, edgecolor="black",
            linewidth=0.6, label="$E_{ads}$")
b2 = ax.bar(x + w / 2, e_vac, w, color=COLOR_LN, edgecolor="black",
            linewidth=0.6, label="$E_{vac}$")

for bars in (b1, b2):
    for rect in bars:
        h = rect.get_height()
        ax.annotate(f"{h:.2f}", (rect.get_x() + rect.get_width() / 2, h),
                    xytext=(0, 3 if h >= 0 else -12), textcoords="offset points",
                    ha="center", fontproperties=font_val)

ax.axhline(0, color="black", lw=1.0)
ax.set_xticks(x)
ax.set_xticklabels(elems, fontproperties=font_tick)
ax.set_ylabel("Energy (eV)", fontproperties=font_label)
for lbl in ax.get_yticklabels():
    lbl.set_fontproperties(font_tick)
ax.legend(prop=font_legend, frameon=False, ncol=2, loc="upper left")
ax.margins(y=0.15)
clean_axes(ax)
save(fig, "grouped_bars_demo", outdir=os.path.join(os.path.dirname(__file__), "..", "assets"))
