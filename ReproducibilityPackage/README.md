# CASL pilot study: supporting records and recomputation package (S6)

Companion to: "AI-Native Medical Device Software Factories: Closing the IEC 62304 and ISO 13485 Design Documentation Gap".

## Contents
| Path | What it is |
|---|---|
| ../03_Supplementary_S1-S5/ | S1 checklist and team assessments; S2 cycle time and comparison; S3 agent acceptance; S4 auditor record (PDF); S5 protocol v1.3 (PDF) |
| data/ | Derived tables extracted from S1-S3 by the script (real records only, no synthetic rows) |
| code/recompute_headlines.py | Recomputes each figure in manuscript Table VI and prints PASS or FAIL |
| DATA_DICTIONARY.md | Field meanings |
| CHECKSUMS.txt | SHA-256 of every file |

## Run

    pip install openpyxl
    python3 code/recompute_headlines.py ../03_Supplementary_S1-S5 data

Expected last line: ALL CHECKS PASSED.

## What can and cannot be reproduced
Recomputable: coverage counts and percentages (S1); phase-table sums, reductions, 24-record sample mean and median (S2); acceptance counts and rates (S3).

Not reproducible from these files: the 20.3-day CASL aggregate (the 24-record sample gives 22.225 days; the aggregate comes from event-level ALM extracts held by the organisation), the median cycle times, 427 of 467 dispositions, pre-consensus auditor sheets, run-in cycle times.

Anonymised records are provided as received. Nothing here is synthetic.

## Version, licence, citation
Version 1.0 (2026-12-07). Licence: [TO BE SET by the organisation before public release]. DOI: [PENDING]. See CITATION.cff.
