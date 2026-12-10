# intranges 1.0.0 certification report

Reviewed revision: `24d5d8926568821878ad2699f64a36226b4d7103`. The release archives do not include this report.

## Final scorecard

| Item | Result | Evidence |
| --- | --- | --- |
| 1 | PASS | Public exports, signatures, behavior and pickle compatibility compared with PyPI 0.2.0. The explicit `IntRanges.parse` keywords and other deliberate changes are recorded in the changelog. |
| 2 | PASS | All 22 public exports resolve from `intranges`; docs and examples use public imports. |
| 3 | PASS | 68 doctests, eight Python documentation blocks and CLI transcript examples ran. |
| 4 | PASS | Strict mypy passed for source and tests; installed wheel includes `py.typed`. |
| 5 | PASS | Typed parse, bounds and size errors retain offsets. Invalid dialects raise TypeError without reading custom attributes; CLI usage and I/O diagnostics are bounded. |
| 6 | PASS | Contracts cover public names, formatting, set operations, stride, count, caps, closed output and exact CLI exit codes. |
| 7 | PASS | All five primary pins verified, including IETF RFC 9110, kernel CPU lists, util-linux taskset, Slurm and CUPS; 220 independent standard-library differential controls. |
| 8 | PASS | Exact installed wheel tested in a new venv and in a separate actual PyPI 0.2.0 upgrade. Both Windows and Ubuntu ran installed consumer tests and actual console commands. |
| 9 | PASS | Seeded malformed and custom dialect inputs, 600 set/count checks, width and span caps, non-echo diagnostics and real closed streams on both platforms. |
| 10 | PASS | Eight native Windows interpreters and Ubuntu 3.14.4 each passed all 411 cases. |
| 11 | PASS | Both native artifacts passed strict Twine. README and GUIDE describe limits, installed use and each protocol subset. |
| 12 | PASS | Dated 1.0.0 changelog records the stable API and deliberate changes from 0.2.0. |
| 13 | PASS | Version 1.0.0, Production/Stable, Python 3.10 through 3.14, MIT metadata, project links and no runtime dependencies. |
| 14 | PASS | 18 wheel entries and 37 sdist files inspected. RECORD hashes, license, typing marker and console metadata verified. No copied upstream documents or scratch files. |
| 15 | PASS | Ruff format and lint, strict mypy and pytest passed independently. |
| 16 | PASS | Independent reviewer audited exact archives, upgrade, nine test reports plus a dedicated upgrade run, 13 named mutations and all lens evidence. No open findings. |
| 17 | Ready | Release branch `release/1.0.0`; merge and registry verification are recorded separately. |
| 18 | PASS | All 13 author mutations were detected by named contract checks. The code used by the round and the wheel are identical at the reviewed revision. |
| 19 | PASS | Five independent lenses converged on the reviewed revision. |

## Interpreter results

| Platform and CPython | Passed | Skipped | Time |
| --- | ---: | ---: | ---: |
| Windows 3.10.19 | 411 | 0 | 14.53 s |
| Windows 3.11.9 | 411 | 0 | 13.79 s |
| Windows 3.11.11 (Blender) | 411 | 0 | 17.17 s |
| Windows 3.12.12 | 411 | 0 | 11.73 s |
| Windows 3.13.2 | 411 | 0 | 13.52 s |
| Windows 3.13.17 | 411 | 0 | 12.17 s |
| Windows 3.14.2 | 411 | 0 | 12.82 s |
| Windows 3.14.2t (GIL disabled) | 411 | 0 | 14.04 s |
| Ubuntu 3.14.4 (WSL) | 411 | 0 | 11.87 s |

Every row ran with pytest-timeout and all five verified primary files. Native rows used the installed wheel for their clean-install cases; Ubuntu also ran the actual upgrade. Windows 3.13.17 ran four separate PyPI upgrade cases in 8.01 s. The stale Windows 3.13.11t registry entry had no executable at its registered path.

## Distribution and upgrade

The baseline wheel downloaded from public PyPI (0.2.0) had SHA-256 `9d91b3802f752ef4cd29658ccc5a15fc316da36fc1d504da809b811ef55bf6c5`. The audited 1.0.0 wheel had SHA-256 `e569d1c8a6f1d3120330d8b712917dc75d61dccd4e54cef2af31f01e88ce9548` and the sdist `f94e69d927af75ddb44ad16e62adb6ae587c495996d3f6dbe47f1d9a32534dfe`. From the preceding revision, the wheel is byte-identical and the sdist changes only `tests/test_dialects.py`.

## Independent QA

| Lens | Result | Evidence |
| --- | --- | --- |
| A: API and docs | PASS | 22 exports and 104 legacy outcomes; 68 doctests and eight examples. Exact wheel rechecked at the new inclusive HTTP boundary. |
| B: Correctness and references | PASS | Five primary pins, 220 seeded standard-library controls and 138 custom separator checks. Independently verified 25 HTTP boundary cases at five endpoints on the final revision. |
| C: Robustness | PASS | 3,000 seeded dialect/input checks, 600 set/count comparisons and real closed readers on Windows and Ubuntu. Four custom dialect configurations at fourfold input grew 1.37 to 2.77 times; nine final targeted cases passed. |
| D: Packaging and end to end | PASS | Both archives and all nine interpreter records verified. Separate clean and actual upgrade venvs, 22 public signatures, six pickle protocols and nine CLI vectors. |
| E: Contract strength | PASS | Eleven independent mutants detected on the final revision, including the inclusive HTTP bound. All 13 package files restored after each case, with baseline and final checks green. |

## Author mutation evidence

The author round ran on 9a8d5f1. R6 adds only an HTTP boundary test; the package and wheel are identical. The union of all mutation-target tests passed before injection. Each change was
made alone in a fresh private checkout and restored before the next one.
Each row exited 1 with a failing contract case in JUnit XML; none failed because
of a collection or interpreter error.

| Mutation | Test that caught it |
| --- | --- |
| Drop inclusive count | test_contract[count] |
| Do not merge touching spans | test_contract[normalize] |
| Include exclusive range stop | test_contract[compact] |
| Drop membership at upper endpoint | test_membership |
| Reject the exact allocation cap | test_parse_size_guard_checks_before_allocating |
| Bypass premerge span cap | test_span_cap_counts_repeated_tokens_before_merging |
| Skip out-of-order rejection | test_contract[parse_ranges] |
| Move suffix start down one | test_contract[HTTP] |
| Disable HTTP end clamp | test_http_clamps_and_rejects_unsatisfiable |
| Skip dialect type checks | test_dialect_type_is_checked_without_reading_attributes |
| Ignore requested field width | test_contract[compact] |
| Do not flush successful argparse output | test_closed_stdout_exits_quietly |
| Reject padding before a literal whitespace separator | test_whitespace_range_separators_allow_padding |
