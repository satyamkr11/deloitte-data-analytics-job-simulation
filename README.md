# Deloitte Australia Data Analytics Job Simulation

**Forage virtual job simulation** · Satyam Kumar Singh

Completed two practice analyses for the Daikibo scenario in the [Deloitte Australia Data Analytics Job Simulation on Forage](https://www.theforage.com/simulations/deloitte-au/data-analytics-s5zy). This was a job simulation, not employment or a traditional internship at Deloitte.

## Factory telemetry: where to investigate downtime

The Tableau dashboard compares aggregate **Unhealthy** readings across factories, then helps investigate which device types contribute to the selected factory. In the saved view, **Seiko** has the largest factory bar and **LaserWelder** dominates the selected Seiko device view. This would make the Seiko laser welder the first candidate for a closer review in the exercise. A raw downtime total is not a reliability rate; a rate comparison would also need comparable device counts and monitored time.

![Original Tableau screenshot showing downtime by factory and device type with Seiko selected](tableau-dashboard.png)

[Open the original dashboard screenshot](tableau-dashboard.png). The live Tableau workbook and source telemetry are not in this repository, so the interactivity and raw-data calculations cannot be rerun from these files.

## Equality-score classification: verified workbook

The Excel deliverable groups the simulation’s provided scores by absolute magnitude. The sign indicates direction, while the class uses magnitude only.

| Absolute equality score | Class | Verified rows |
| --- | --- | ---: |
| 0–10 | Fair | 19 |
| 11–20 | Unfair | 11 |
| 21–100 | Highly Discriminative | 7 |
| | **Total** | **37** |

The audit found **no label mismatches, invalid rows, or repeated factory/job-role keys**. Eighteen rows fall outside the Fair band under this exercise’s rules. These labels are not legal or causal findings about a real employer, and no raw compensation data are included.

[Open the original Excel workbook](Task%205%20Equality%20Table%20Completed.xlsx) · [View the Forage completion certificate](deloite%20certificate.pdf)

## Verify locally

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python audit_equality.py "Task 5 Equality Table Completed.xlsx"
```

The read-only verifier checks score boundaries, stored classifications, and factory/job-role uniqueness without changing the workbook. The original Excel and Tableau deliverables and the certificate are preserved.
