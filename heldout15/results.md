# Held-out set 15: results

Frozen 0.13.2 against the released 0.13.1, 0.12 and 0.11 on matched pairs, as registered in [registration.md](registration.md) (accepted 2026-12-04, stamped before any catalogue read or download). The tools and their SHA-256 are in [materials/](materials/). Each version scored every file once.

## Verdict

**Not decided: 19 counted originals of the 30 the registration requires.** An original counts when every version scored it and at least 8 of its recipes have all three twins scored by every version. With fewer than 30 counted originals the registration reports every mark and decides nothing. No claim is made.

## Tools

| Version | Rules | SHA-256 of the scoring tool |
|---|---|---|
| 0.11 | v11.0 | `7aecce250d2284d8e4b2735a1682e3b74dbb302051e3a08ce4eb995e2bea80d3` |
| 0.12 | v12.0 | `0d173bd59818d78ab24f5866a12d538b5af92897681c14236cd011443a446795` |
| 0.13.1 | v13.1 | `595b4b39d763bc185caac3b903b661c05729676bd4718056199dd2e129e016f6` |
| 0.13.2 | v13.2 | `32dacfffb0208205dd947e5232dc0ae6469108f305df660ce564e6a1fd1ed65c` |

## Originals

68 originals were drawn and downloaded under the registered rules (https only, every hop on a listed file host, at most 200 MB as downloaded and decompressed, plain text or gzip, 500 to 500,000 rows, at least 3 columns, one request at a time per host 2 seconds apart). 25 were kept (Eurostat 3, Harvard Dataverse 9, Statistics Denmark 7, Statistics Sweden 6) and 43 were excluded and not replaced:

| Publisher | Reason | Tables |
|---|---|---|
| Dryad | HTTP 403 | 11 |
| Eurostat | fewer than 500 rows | 5 |
| Eurostat | larger than 200 MB | 2 |
| Harvard Dataverse | fewer than 500 rows | 3 |
| PANGAEA | HTTP 400 | 2 |
| PANGAEA | HTTP 401 | 1 |
| PANGAEA | a zip archive, not a direct file | 3 |
| PANGAEA | first line is not a table header (fewer than 3 columns) | 8 |
| Statistics Denmark | fewer than 500 rows | 1 |
| Statistics Denmark | larger than 200 MB | 2 |
| Statistics Sweden | fewer than 500 rows | 4 |
| figshare | redirected to a host that is not on the list | 1 |

Of the 25 kept, 24 could be read by the twin generator, 5 had fewer than 8 applicable recipes, and **19 counted**. 771 twins were scored by each of the four versions; 666 twins of the counted originals enter the marks (222 chains). The per-file record, with licences and SHA-256, is [files.csv](files.csv); every score is [scores.json](scores.json).

## Rulings during the download

Given by the reviewer during the run, each recorded in the download record:

1. The download tool was written after the registration was published and applies only the published rules. A PANGAEA text file whose leading comment block does not parse as a table fails the shape rule and is excluded; no header is stripped.
2. Statistics Denmark and Statistics Sweden tables first requested with a wrong address (the bench named variables by label, or selected no values) are requested again from the same host under the same rules, with the variable ids of the publisher's own metadata and every value selected. A table that then exceeds 500,000 rows or 200 MB is excluded; nothing is sliced.
3. Dryad: no account or token. The publisher's own public file link is tried once for each file, on the host list; a refusal keeps the file excluded.
4. Two PANGAEA requests that answered HTTP 503 are repeated once with the same inputs. The HTTP 400 and 401 answers, the zip archives and the figshare file whose host is not on the list stay excluded.
5. The publisher's cell limit stopped three Statistics Denmark requests (O-014 (BOL202), O-016 (NKSFK), O-019 (NAIO4)); each is requested once in the publisher's own BULK format, the whole table as delimited text, from the same host under the same rules. Two (O-014 and O-016) then exceed 200 MB and are excluded; O-019 is kept.
6. The record of each pass was reviewed before any twin was made.

## Marks

Percent, with the 95% percentile bootstrap interval by original (10,000 resamples, seed 15). The five marks are recomputed from [scores.json](scores.json) by the script that writes this page, and the page is not written when one differs from [marks.json](marks.json).

| Mark | 0.11 | 0.12 | 0.13.1 | 0.13.2 |
|---|---|---|---|---|
| P1 the twin scores lower | 74.8 [66.9, 82.1] | 76.7 [69.0, 83.5] | 79.9 [72.9, 85.8] | 80.7 [74.1, 86.3] |
| P2 never rises | 96.8 [94.6, 99.1] | 96.8 [94.6, 99.1] | 95.0 [89.7, 98.7] | 93.7 [88.2, 97.8] |
| P3 falls with the burden (rho x 100) | 14.4 [5.6, 22.8] | 17.4 [9.2, 25.7] | 31.3 [23.2, 38.5] | 32.8 [24.1, 41.1] |
| G1 originals below 50 | 47.4 [26.3, 68.4] | 47.4 [26.3, 68.4] | 15.8 [0.0, 31.6] | 15.8 [0.0, 31.6] |
| G2 originals at 90 or more | 47.4 [26.3, 68.4] | 42.1 [21.1, 63.2] | 73.7 [52.6, 89.5] | 73.7 [52.6, 89.5] |

0.13.2 minus each other version, in percentage points (rho x 100 for P3), with the interval on the same resamples:

| Difference | P1 | P2 | P3 | G1 | G2 |
|---|---|---|---|---|---|
| 0.13.2 minus 0.11 | +5.9 [-2.3, +13.9] | -3.2 [-9.1, +1.3] | +18.4 [+8.6, +28.3] | -31.6 [-52.6, -10.5] | +26.3 [+0.0, +52.6] |
| 0.13.2 minus 0.12 | +4.0 [-2.9, +10.4] | -3.2 [-9.1, +1.3] | +15.3 [+5.8, +24.7] | -31.6 [-52.6, -10.5] | +31.6 [+10.5, +52.6] |
| 0.13.2 minus 0.13.1 | +0.8 [+0.1, +1.8] | -1.4 [-2.8, +0.0] | +1.5 [-0.2, +4.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |

## Per recipe

P1 and P2 in percent for 0.11, 0.12, 0.13.1, 0.13.2; chains is the number of counted originals the recipe applies to.

| Recipe | Chains | P1 | P2 |
|---|---|---|---|
| D1 | 19 | 81.6 / 83.3 / 83.3 / 83.3 | 100.0 / 100.0 / 94.7 / 94.7 |
| D2 | 14 | 81.0 / 82.1 / 85.7 / 88.1 | 100.0 / 100.0 / 100.0 / 100.0 |
| D3 | 18 | 85.2 / 86.1 / 84.3 / 84.3 | 100.0 / 100.0 / 94.4 / 94.4 |
| D4 | 19 | 84.2 / 86.8 / 97.4 / 97.4 | 100.0 / 100.0 / 100.0 / 100.0 |
| D5 | 19 | 81.6 / 84.2 / 94.7 / 94.7 | 94.7 / 94.7 / 94.7 / 94.7 |
| D6 | 19 | 54.4 / 56.1 / 53.5 / 51.8 | 94.7 / 94.7 / 89.5 / 89.5 |
| D7 | 17 | 84.3 / 87.3 / 97.1 / 97.1 | 94.1 / 94.1 / 100.0 / 100.0 |
| D8 | 18 | 49.1 / 48.1 / 48.1 / 48.1 | 100.0 / 100.0 / 100.0 / 100.0 |
| D9 | 19 | 83.3 / 86.0 / 83.3 / 83.3 | 100.0 / 100.0 / 84.2 / 84.2 |
| D10 | 18 | 85.2 / 87.0 / 93.5 / 93.5 | 100.0 / 100.0 / 94.4 / 94.4 |
| D11 | 19 | 54.4 / 56.1 / 53.5 / 61.4 | 100.0 / 100.0 / 100.0 / 84.2 |
| D12 | 6 | 61.1 / 61.1 / 77.8 / 77.8 | 33.3 / 33.3 / 83.3 / 83.3 |
| D13 | 17 | 81.4 / 85.3 / 88.2 / 90.2 | 100.0 / 100.0 / 94.1 / 94.1 |

## The registered conditions, for information

Shown as the registration states them. They decide nothing with fewer than 30 counted originals.

| Condition | Mark | Difference | Interval | Needs | Result |
|---|---|---|---|---|---|
| 1 better tracking | P1 | 0.13.2 minus 0.11 | [-2.3, +13.9] | wholly above 0 | not met |
| 1 better tracking | P1 | 0.13.2 minus 0.12 | [-2.9, +10.4] | wholly above 0 | not met |
| 1 better tracking | P3 | 0.13.2 minus 0.11 | [+8.6, +28.3] | wholly above 0 | met |
| 1 better tracking | P3 | 0.13.2 minus 0.12 | [+5.8, +24.7] | wholly above 0 | met |
| 2 not worse than 0.13.1 | P1 | 0.13.2 minus 0.13.1 | [+0.1, +1.8] | not wholly below 0 | met |
| 2 not worse than 0.13.1 | P2 | 0.13.2 minus 0.13.1 | [-2.8, +0.0] | not wholly below 0 | met |
| 2 not worse than 0.13.1 | P3 | 0.13.2 minus 0.13.1 | [-0.2, +4.0] | not wholly below 0 | met |
| 3 monotone | P2 | 0.13.2 minus 0.11 | [-9.1, +1.3] | not wholly below 0 | met |
| 3 monotone | P2 | 0.13.2 minus 0.12 | [-9.1, +1.3] | not wholly below 0 | met |
| 4 fair to good tables | G1 | 0.13.2 minus 0.11 | [-52.6, -10.5] | not wholly above 0 | met |
| 4 fair to good tables | G1 | 0.13.2 minus 0.12 | [-52.6, -10.5] | not wholly above 0 | met |
| 4 fair to good tables | G1 | 0.13.2 minus 0.13.1 | [+0.0, +0.0] | not wholly above 0 | met |

## Counted originals

Score of each counted original under 0.11 / 0.12 / 0.13.1 / 0.13.2.

| Id | Title | Score |
|---|---|---|
| O-001 | Total population having neither a bath, nor a shower, nor indoor flush | 0 / 0 / 0 / 0 |
| O-002 | Public corporations | 100 / 100 / 100 / 100 |
| O-013 | Marriages per 1 January | 0 / 30 / 90 / 90 |
| O-015 | Accrued civil servant pension for active civil servants | 100 / 100 / 100 / 100 |
| O-017 | Employees | 100 / 76 / 57 / 57 |
| O-018 | Employed | 18 / 30 / 91 / 91 |
| O-019 | Input-output table. Totals of supply by use and price unit | 44 / 44 / 92 / 92 |
| O-020 | Migration among young people (15-29 years) | 98 / 98 / 99 / 99 |
| O-025 | Elected candidates in the elections to the Municipal Councils by regio | 0 / 0 / 95 / 95 |
| O-028 | Income standard among children and young persons aged 0–21 living at h | 0 / 0 / 96 / 96 |
| O-032 | Children and young persons aged 0–21 with Swedish and foreign backgrou | 0 / 0 / 15 / 15 |
| O-049 | structured dataset of 8,000 editor-curated legal principles (prakaran) | 30 / 30 / 85 / 85 |
| O-054 | AqSolDB: A curated reference set of aqueous solubility and 2D descript | 100 / 100 / 100 / 100 |
| O-057 | African Refugee Camps Dataset | 0 / 0 / 12 / 12 |
| O-062 | Well-curated Virtual High-Throughput Screening Results from PubChem Da | 100 / 100 / 100 / 100 |
| O-064 | Historical Information System of Territorial Administrations / sistat. | 100 / 100 / 100 / 100 |
| O-066 | Pantheon 1.0, A Manually Verified Dataset of Globally Famous Biographi | 84 / 84 / 99 / 99 |
| O-067 | A curated library of 8657 organic carboxylates for battery electrodes  | 100 / 100 / 100 / 100 |
| O-068 | Validated Names for Experimental Studies on Race and Ethnicity | 100 / 100 / 100 / 100 |

## Before the formal run

The pipeline (twin generation, hashing, scoring, deletion) was tried once on O-068 and its twins before the formal run, in two runs. All 39 twin scores of both runs equal the formal scores for all four versions.
