export const labels = {
  "title": "Qantara",
  "tag": "Suez Canal economics",
  "heading": "How much capacity should we reserve?",
  "intro": "Compare monthly flexibility with a fixed contract for ship services. Each plan uses earlier years and is evaluated on the chosen year.",
  "controls": [
    [
      "Test year",
      2025,
      2024,
      2023,
      2022
    ],
    [
      "Relative shortage cost",
      2,
      4,
      8
    ],
    [
      "Monthly change limit",
      50,
      150,
      400
    ],
    [
      "Years of history",
      3,
      1,
      5
    ]
  ],
  "labels": [
    "Actual transits",
    "Planned capacity",
    "Plan cost · points",
    "Fixed cost · points"
  ],
  "chart": "Ship transits and capacity by month",
  "legend": [
    "Actual",
    "Planned"
  ],
  "columns": [
    "Month",
    "Actual",
    "Planned",
    "Fixed",
    "Shortfall"
  ],
  "source": "Suez Canal Authority · 144 months · 2014–2025",
  "caveat": "Points penalize shortages, excess capacity and changes. Lower is better. This exercise neither measures revenue nor guides canal operations.",
  "model": "Monthly forecast error · ships",
  "method": "Mean absolute error over 48 months. Repeating the last month beat the trained models. Annual capacity planning is separate from this forecast."
}
export const page = {
  "إعادة ضبط": "Reset",
  "تحميل البيانات…": "Loading records…",
  "مختبر البيانات": "Model evaluation",
  "تفاصيل السيناريو": "Scenario records",
  "بحث في الجدول": "Search records",
  "تنزيل CSV ↓": "Download CSV ↓",
  "السابق": "Previous",
  "التالي": "Next",
  "مصادر البيانات ↗": "Data sources ↗",
  "· اقتصاص للعرض": "· cropped for display",
  "سفينة الحاويات كونتي سينغا": "The container ship Conti Singa",
  "قنطرة": "Qantara",
  "اقتصاد قناة السويس": "Suez Canal economics",
  "قنطرة | اقتصاد قناة السويس": "Qantara | Suez Canal economics"
}
export const places = {}
