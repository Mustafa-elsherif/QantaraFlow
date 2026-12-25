# قنطرة · QantaraFlow

[افتح المنصة بالعربي](https://mustafa-elsherif.github.io/QantaraFlow/) · [English dashboard](https://mustafa-elsherif.github.io/QantaraFlow/?lang=en)

المنصة بتفتح بالعربي. تقدر تغيّر اللغة من غير ما تفقد السيناريو أو ترتيب الجدول أو بحثك. ملف CSV بيتنزّل بلغة العرض.

**[Inspect monthly ship traffic alongside capacity scenarios](https://mustafa-elsherif.github.io/QantaraFlow/)** · Change a scenario, inspect the paired values and export the matching records.

Photo for context only · <a href="https://commons.wikimedia.org/wiki/File:Conti_Singa_(ship,_1996)_001.jpg">Vyacheslav Argenberg from Seattle, WA, USA</a> · <a href="https://creativecommons.org/licenses/by/2.0">CC BY 2.0</a> · اقتصاص للعرض. The figures below use the documented data and scenario assumptions.

Monthly Suez Canal traffic, forecast backtests and robust service capacity planning from published Egyptian statistics.

**[Open the Arabic dashboard](https://mustafa-elsherif.github.io/QantaraFlow/)** · [Methods](docs/METHOD.md) · [Data provenance](docs/DATA.md) · [Reproduction](docs/RUNBOOK.md) · [Releases](https://github.com/Mustafa-elsherif/QantaraFlow/releases)

نحجز سعة قد إيه قبل بداية السنة؟ قارن خطة شهرية مرنة بعقد ثابت لخدمات السفن. الخطة بتتحدد من السنين السابقة وبنشوف نتيجتها على السنة المختارة.

![Arabic planning dashboard](docs/images/live.png)

## Default scenario

In 2025 the three-year flexible plan scored 12,222 loss points versus 13,042 for a fixed contract. It still planned 24,900 slots for 12,758 actual transits. The previous month was the strongest one-step forecast, with MAE 89.875 vessels across 48 months.

النقاط تعكس عجز السعة وفائضها وتغييرها. لا تمثل إيرادات أو تعليمات لتشغيل القناة. انخفاض التكلفة أفضل.

## How it works

![How it works. 144 months: Published transits, 2014 to 2025. Forecast tests: One step ahead over 48 months. Two contracts: Fixed for the year, or flexible by month. Chosen from the past: Only earlier years decide. Scored on the year: Shortage, surplus and change each cost points.](docs/diagrams/how-it-works.webp)

![Loss in 2025. Points for shortage, surplus and change. Shorter is better.](docs/diagrams/results.webp)

## Explore the evidence

- [Audit the source](notebooks/01-source.ipynb) and inspect [the data checks](results/audit.json).
- [Run the model comparison](notebooks/02-models.ipynb) and examine [full diagnostics](results/models.json).
- [Replay the decisions](notebooks/03-planning.ipynb) across [all 108 scenarios](results/scenarios.json). Change a control, share the URL or filter and download a CSV.
- [Read the optimizer](lab/design.py) and [its regression tests](tests/test_design.py).

## Quick start

    python -m http.server 8000 --bind 127.0.0.1 --directory web

Visit http://127.0.0.1:8000/. The interface runs on static files. The analysis uses Python, NumPy, pandas, SciPy and scikit-learn. [Rebuild everything](docs/RUNBOOK.md) to change the assumptions.

Independent research prototype by [Mustafa ElSherif](https://github.com/Mustafa-elsherif). No institutional endorsement. [MIT](LICENSE) for original software. See [data terms](docs/DATA.md) for source material.
