# publication-figure-toolkit

Matplotlib recipes for publication-ready figures in computational catalysis /
materials science papers. Extracted from a figure-generation workflow used for
DFT manuscripts, with all data replaced by synthetic demo values.

## Design system

One shared module (`figstyle.py`) enforces consistency across every figure:

- Liberation Sans (Arial-metric) for labels/ticks, Liberation Serif italic for *R²*
- Adjusted ASE/Jmol element colors (re-saturated so Sc/Ti/V are distinguishable)
- Muted group palette (3d/4d/5d/lanthanide) — soft but colorful, no neon
- 300 dpi PNG + SVG dual output, tight bbox, white background

## Examples

| Script | Output |
|---|---|
| `examples/energy_profile.py` — cumulative energy levels + parabolic TS arcs | ![energy profile](assets/energy_profile_demo.png) |
| `examples/scaling_relation.py` — descriptor–activity (BEP-style) scatter with fit + R² | ![scaling](assets/scaling_relation_demo.png) |
| `examples/grouped_bars.py` — dopant-series comparison with value labels | ![bars](assets/grouped_bars_demo.png) |

## Usage

```bash
pip install matplotlib numpy
python examples/energy_profile.py   # writes PNG+SVG to assets/
```

Import `figstyle` in your own scripts and pass real data in the same
structures the examples use.

## Notes

- All numbers in the examples are synthetic; no research data is included.
- Level bars use half-width 1/6 of step spacing; TS arcs are single parabolas
  through (level end, TS apex, level start) — see comments in
  `examples/energy_profile.py` for the asymmetric-barrier caveat.
