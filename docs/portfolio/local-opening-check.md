# Local record-opening check

## Procedure fixed before collection

Assignment 2 NFR-01 specifies opening an existing task/blocker within three seconds on at least 95% of local test runs. Measure a signed-in supervisor changing the **View task** selector in the normal Streamlit application. Use a fresh synthetic S1–S5 database and the bounded mock configuration with live access disabled. Initialize the session and position it on S5 before timing. Do not generate candidates or submit decisions.

Use four cycles of S1, S2, S3, S4, S5 in that order, for **20 measured selections**. Start a monotonic timer immediately before selecting the new task. Stop after the Streamlit AppTest rerun returns its UI tree. Check that the selected task and the rendered overview identify the intended case. Count errors, wrong cases and timeouts as failed openings. Keep all observations, including slow ones. No retry or outlier exclusion. Acceptance requires **at least 19 of 20** valid openings in 3.000 seconds or less. Report the nearest-rank 95th percentile and maximum.

The interval includes app rerun, authenticated record access and server-side workbench construction on one Windows machine. Startup, login, browser transport, painting and human interaction are outside this measurement. A pass supports only this warm local scenario. The source dataset and archived AI results are separate from this check.


## Observations · December 6, 2026

To repeat this procedure with the installed development dependencies, run `python docs/portfolio/measure_openings.py` from the repository root. The [offline harness](measure_openings.py) prints one row per opening. A repeat produces a separate measurement.

Windows, Python 3.14.2, Streamlit 1.68.0, application baseline 1bacc12. All 20 selected records matched the returned dashboard. **20/20** met the time limit. Median 36.40 ms, nearest-rank p95 39.31 ms and maximum 41.10 ms. No retries or excluded trials.

| Cycle (milliseconds) | S1 | S2 | S3 | S4 | S5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 34.455 | 36.523 | 34.614 | 36.269 | 36.615 |
| 2 | 34.032 | 37.747 | 36.018 | 38.061 | 39.310 |
| 3 | 36.686 | 37.838 | 41.103 | 35.847 | 36.207 |
| 4 | 34.575 | 37.313 | 36.727 | 35.919 | 34.443 |
