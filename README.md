# قنطرة · QantaraFlow

Monthly Suez Canal traffic, forecast backtests and robust service capacity planning from published Egyptian statistics.

**[Open the Arabic dashboard](https://mustafa-elsherif.github.io/QantaraFlow/)** · [Methods](docs/METHOD.md) · [Data provenance](docs/DATA.md) · [Reproduction](docs/RUNBOOK.md) · [Releases](https://github.com/Mustafa-elsherif/QantaraFlow/releases)

نحجز سعة قد إيه قبل بداية السنة؟ قارن خطة شهرية مرنة بعقد ثابت لخدمات السفن. الخطة بتتحدد من السنين السابقة وبنشوف نتيجتها على السنة المختارة.

![Arabic planning dashboard](docs/images/live.png)

## Default scenario

In 2025 the three-year flexible plan scored 12,222 loss points versus 13,042 for a fixed contract. It still planned 24,900 slots for 12,758 actual transits. The previous month was the strongest one-step forecast, with MAE 89.875 vessels across 48 months.

النقاط تعكس عجز السعة وفائضها وتغييرها. لا تمثل إيرادات أو تعليمات لتشغيل القناة. انخفاض التكلفة أفضل.

## Explore the evidence

- [Audit the source](notebooks/01-source.ipynb) and inspect [the data checks](results/audit.json).
- [Run the model comparison](notebooks/02-models.ipynb) and examine [full diagnostics](results/models.json).
- [Replay the decisions](notebooks/03-planning.ipynb) across [all 108 scenarios](results/scenarios.json). Change a control, share the URL or filter and download a CSV.
- [Read the optimizer](lab/design.py) and [its regression tests](tests/test_design.py).

## Quick start

    python -m http.server 8000 --bind 127.0.0.1 --directory web

Visit http://127.0.0.1:8000/. The interface runs on static files. The analysis uses Python, NumPy, pandas, SciPy and scikit-learn. [Rebuild everything](docs/RUNBOOK.md) to change the assumptions.

Independent research prototype by [Mustafa ElSherif](https://github.com/Mustafa-elsherif). No institutional endorsement. [MIT](LICENSE) for original software. See [data terms](docs/DATA.md) for source material.
