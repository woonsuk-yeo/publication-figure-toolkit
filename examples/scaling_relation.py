"""Descriptor–activity scaling (BEP-style) scatter with fit and R².

Demo data only: random points around a synthetic linear relation,
labeled by 3d transition metal dopant.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np
import matplotlib.pyplot as plt
from figstyle import ELEMENT_COLORS, font_label, font_tick, font_r2, font_elem, save, clean_axes

rng = np.random.default_rng(42)
elems = list(ELEMENT_COLORS)
x = np.linspace(0.4, 2.6, len(elems)) + rng.normal(0, 0.08, len(elems))
y = 0.62 * x + 0.35 + rng.normal(0, 0.10, len(elems))

slope, icpt = np.polyfit(x, y, 1)
r2 = 1 - np.sum((y - (slope * x + icpt)) ** 2) / np.sum((y - y.mean()) ** 2)

fig, ax = plt.subplots(figsize=(6, 5.5))
xf = np.linspace(x.min() - 0.15, x.max() + 0.15, 50)
ax.plot(xf, slope * xf + icpt, color="#666666", lw=1.6, ls="--", zorder=1)

for xi, yi, el in zip(x, y, elems):
    ax.scatter(xi, yi, s=130, color=ELEMENT_COLORS[el], edgecolor="black",
               linewidth=0.8, zorder=3)
    ax.annotate(el, (xi, yi), xytext=(6, 7), textcoords="offset points",
                fontproperties=font_elem)

ax.text(0.05, 0.92, f"$R^2$ = {r2:.2f}", transform=ax.transAxes,
        fontproperties=font_r2)
ax.set_xlabel("Descriptor, $E_{vac}$ (eV)", fontproperties=font_label)
ax.set_ylabel("Barrier, $E_a$ (eV)", fontproperties=font_label)
for lbl in ax.get_xticklabels() + ax.get_yticklabels():
    lbl.set_fontproperties(font_tick)
clean_axes(ax)
save(fig, "scaling_relation_demo", outdir=os.path.join(os.path.dirname(__file__), "..", "assets"))
