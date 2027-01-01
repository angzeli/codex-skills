# Angze plot style spectral A/B evaluation

This page covers the three spectra. For category colours, consistency across
subsets and ordered levels, see the separate [resistor colour-policy
comparison](resistor_colour_eval/README.md) and its [rerun instructions](resistor_colour_eval/README.md#rerun).

- **A**: ordinary Matplotlib with no plotting skill.
- **B**: ordinary self-contained Matplotlib using only
  `skills/angze-plot-style/SKILL.md` as the style treatment.

The inputs are `data/ir.csv`, `data/uv_vis.csv`, and `data/xrd.csv`. Each file
contains three paired PDI x/y series. The shared `common.py` fixes only parsing,
series identities, labels, and the conventional decreasing IR wavenumber axis.
No smoothing, normalization, offset, baseline correction, or peak annotation is
applied.

## Rerun

Use a clean checkout. Reruns replace the local files in `outputs/`.
The [original spectral PNGs](frozen/outputs/A_baseline/) are tracked separately.

From the repository root, use a Python environment with Matplotlib. Record the
[rendering environment](#rendering-environment) before comparing frozen files.

```bash
python_bin=${ANGZE_PLOT_STYLE_PYTHON:-python3}
MPLBACKEND=Agg "$python_bin" evals/angze-plot-style/renderers/baseline/render.py
MPLBACKEND=Agg "$python_bin" evals/angze-plot-style/renderers/skill/render.py
"$python_bin" evals/angze-plot-style/prepare_comparison.py
```

Condition outputs are under `outputs/A_baseline/` and `outputs/B_skill/`; the
six review PNGs are under `outputs/comparison/`. Generated outputs are ignored
by Git but remain local for inspection.

B does not import `angze_plot_style.py`, alter `sys.path`, or depend on the
skill references/assets/forensics. No other plotting skill was intentionally
read or used for this evaluation.

Isolation limitation: this evaluation was run in a conversation that had
already exposed `angze-plot-style` during earlier skill-development tasks.
Although A was completed and hash-frozen before `SKILL.md` was opened during
this evaluation run, the comparison is not strictly blinded.

## Rendering environment

These notes apply to both comparisons. Use a clean checkout and an empty
Matplotlib configuration directory for a fresh run. Record the checkout
revision and run this diagnostic in the same shell as the renderers.

```bash
MPLCONFIGDIR=$(mktemp -d) || exit 1
export MPLCONFIGDIR
python_bin=${ANGZE_PLOT_STYLE_PYTHON:-python3}
MPLBACKEND=Agg "$python_bin" - <<'PY'
import platform
from pathlib import Path
import matplotlib as mpl
from matplotlib import font_manager, ft2font
import numpy
import PIL

print(platform.system(), platform.mac_ver()[0] or platform.release(), platform.machine())
print("Python", platform.python_version(), "Matplotlib", mpl.__version__,
      "NumPy", numpy.__version__, "Pillow", PIL.__version__)
print("Backend", mpl.get_backend(), "FreeType", ft2font.__freetype_version__)
for arm, settings in [("A", {}), ("B", {"font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"]})]:
    with mpl.rc_context(settings):
        for weight in ("normal", "bold"):
            font = font_manager.FontProperties(weight=weight)
            print(arm, weight, Path(font_manager.findfont(font)).name)
PY
```

The baseline uses Matplotlib defaults. The skill renderers try Arial, Helvetica,
Liberation Sans and DejaVu Sans in order, with STIX Sans for math text. Font
availability and FreeType can affect glyph widths and tight bounding boxes.
PNG metadata and compression can change bytes even when pixels agree.

## Interpreting a replay

Resolve paths relative to the [spectral freeze](baseline_freeze.json) or the
[resistor freeze](resistor_colour_eval/baseline_freeze.json) that lists them.
For each `output_sha256` entry, prefix its path with `frozen/` to locate the
archived original. The unprefixed path is the current replay. All six originals
identify Matplotlib 3.8.0 in their PNG metadata. The rest of the original
environment is unknown. Keep the original digests when a replay differs.

Verify both archives from the repository root without rendering anything.

```bash
python3 -m unittest discover -s evals/angze-plot-style/fixtures -p test_frozen_baselines.py
```

- **Numerical agreement** requires checking the plotted values, units and
  series order against the CSV and the shared loader. Matching source hashes
  establish which inputs and code were used.
- **Visual agreement** requires inspecting corresponding images at the same
  scale for clipping, labels, axis direction, colours and series identity.
  The comparison directory pairs A and B from the current run. Use the corresponding
  archived original to compare a replay with the historical baseline.
- **Byte identity** requires a match to each recorded `output_sha256` digest.
  A mismatch alone cannot establish a change in the data or appearance.

A replay of the `4d6affc` rendering sources on macOS arm64 used Python 3.12.0,
Matplotlib 3.11.2, NumPy 2.6.0, Pillow 13.0.0, Agg and FreeType 2.14.3.
The diagnostic resolved DejaVu Sans for A and Arial for B. All ten recorded
source and input hashes matched. Each suite produced six comparison PNGs.
None of the six baseline PNGs matched the historical digests. The freezes do
not specify the original rendering environments, so the cause remains unknown.
Numerical and visual equivalence were not assessed in this replay.
