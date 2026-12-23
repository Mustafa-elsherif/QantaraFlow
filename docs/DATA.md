# Data provenance

Egyptian Suez Canal Authority, Navigation Annual Reports 2015, 2017, 2019, 2021, 2023 and 2025, Table 2. Each edition supplies its own year and the preceding year. The linked PDFs remain with the publisher. The repository contains transcribed statistics and source checksums.

Use pdftotext -layout on the first 15 pages, then pass the text and edition year to lab.tables.parse. It verifies twelve rows and reconciles vessel totals exactly. The tolerance for net tonnage totals is six thousand units of net tonnage because components are rounded. See results/totals.json. Each record contains month, vessel transits, net tonnage in thousands and report year. Net tonnage is distinct from freight carried and receipts. These final retrospective figures can differ from first releases.

[Publisher links and extraction metadata](../data/sources.json). The MIT license covers original code only. Preserve upstream attribution and review applicable terms before redistribution or commercial reuse.
