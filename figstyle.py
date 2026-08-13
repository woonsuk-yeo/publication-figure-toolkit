"""Shared design system for publication figures (fonts, colors, output).

Import this module from every figure script to keep styling consistent.
All values follow a design system developed for DFT catalysis papers:
Liberation Sans (Arial-metric) fonts, adjusted ASE/Jmol element colors,
300 dpi PNG + SVG dual output.
"""

import os

import matplotlib
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt

matplotlib.rcParams["mathtext.default"] = "regular"

FONT = "Liberation Sans"

# ── Font presets ──
font_label = fm.FontProperties(family=FONT, size=16)
font_tick = fm.FontProperties(family=FONT, size=15)
font_panel = fm.FontProperties(family=FONT, size=18, weight="bold")
font_legend = fm.FontProperties(family=FONT, size=14)
font_val = fm.FontProperties(family=FONT, size=12)
font_r2 = fm.FontProperties(
    family="Liberation Serif", size=17, weight="bold", style="italic"
)
font_elem = fm.FontProperties(family=FONT, size=13, weight="bold")

# ── Element colors (ASE/Jmol, re-saturated for distinguishability) ──
ELEMENT_COLORS = {
    "Sc": "#999999", "Ti": "#4a8fa8", "V": "#444450",
    "Cr": "#5566cc", "Mn": "#9944cc", "Fe": "#df6633",
    "Co": "#dd4466", "Ni": "#33aa33", "Cu": "#cc8822",
    "Zn": "#8888cc",
}

# ── Group colors (soft but colorful; no desaturated gray, no neon) ──
COLOR_3D = "#5B7FC7"  # muted steel blue
COLOR_4D = "#8E6DB5"  # muted violet
COLOR_5D = "#D4758B"  # muted rose
COLOR_LN = "#4EA8A6"  # muted teal
ACCENT = "#d6455b"


def save(fig, name, outdir="./output_figures"):
    """Save a figure as 300-dpi PNG and SVG with tight bbox."""
    os.makedirs(outdir, exist_ok=True)
    for ext in ("png", "svg"):
        fig.savefig(
            f"{outdir}/{name}.{ext}", dpi=300,
            bbox_inches="tight", facecolor="white",
        )
    print(f"saved: {outdir}/{name}.png / .svg")


def clean_axes(ax, lw=1.2):
    """Uniform spine width + inward ticks."""
    for spine in ax.spines.values():
        spine.set_linewidth(lw)
    ax.tick_params(direction="in", width=lw, length=4)
