# A10: interval scores in mg/kg

Read-only summary of the saved A10 outputs in `results/v0.16/a10/20261218_141906` (tag prereg-v1-a10). No model was fitted, no moisture copy was made and no interval was recomputed.

Each entry is **mean interval score (mg/kg) / median width (mg/kg)**. The interval score is Eq. 14 with alpha = 0.1 (Winkler score; Gneiting & Raftery 2007, doi:10.1198/016214506000001437), computed on bounds back-transformed to mg/kg. Rows are pooled over plots, repeats, held-out-soil folds and levels, as for the R1 ratios. The label-only interval is the same for every copy of a plot, so its row is identical in all three tables.

Methods: M1 = `M1_IS2_W` (the M1 of the manuscript tables, `HERO` in analysis_v10_a7.py:77). The registered `M1_IP_reg` form is given as an extra row. A7a and A7b are the registered A7 methods (W = all states), not the MARMIT-only `_M` sensitivity forms.

## Delivered (unwetted) held-out plots

| method                              | Cu full-mask   | Cu one-pixel   | Zn full-mask   | Zn one-pixel   |
|:------------------------------------|:---------------|:---------------|:---------------|:---------------|
| label-only                          | 1.956 / 1.600  | 1.765 / 1.300  | 8.374 / 6.300  | 7.660 / 5.300  |
| plain CV+                           | 1.475 / 1.065  | 1.502 / 1.048  | 5.191 / 3.646  | 5.678 / 5.347  |
| reference                           | 1.384 / 0.972  | 1.401 / 1.050  | 4.671 / 3.458  | 4.965 / 3.355  |
| M1                                  | 1.419 / 1.098  | 1.390 / 0.981  | 4.929 / 4.049  | 5.169 / 2.816  |
| A7a                                 | 1.570 / 1.376  | 1.448 / 1.207  | 6.239 / 5.519  | 4.971 / 3.706  |
| A7b                                 | 1.386 / 0.955  | 1.417 / 1.053  | 4.716 / 3.517  | 5.038 / 3.366  |
| M1, registered I_P form (extra row) | 1.386 / 1.003  | 1.374 / 0.999  | 4.702 / 3.568  | 4.984 / 2.985  |
| known level                         | not available  | not available  | not available  | not available  |

## Held-out-soil copies (4 leave-one-soil-out soils x 4 levels x 3 repeats, pooled as in Table 6)

| method                              | Cu full-mask   | Cu one-pixel   | Zn full-mask   | Zn one-pixel   |
|:------------------------------------|:---------------|:---------------|:---------------|:---------------|
| label-only                          | 1.956 / 1.600  | 1.765 / 1.300  | 8.374 / 6.300  | 7.660 / 5.300  |
| plain CV+                           | 2.402 / 1.139  | 1.999 / 1.133  | 10.645 / 3.764 | 8.480 / 4.637  |
| reference                           | 2.059 / 1.667  | 2.003 / 1.884  | 8.644 / 5.830  | 8.490 / 7.898  |
| M1                                  | 2.065 / 1.695  | 1.888 / 1.553  | 8.661 / 6.847  | 7.852 / 5.806  |
| A7a                                 | 2.417 / 2.356  | 2.200 / 2.157  | 10.279 / 9.692 | 9.006 / 8.616  |
| A7b                                 | 2.074 / 1.519  | 1.939 / 1.767  | 8.898 / 5.188  | 7.888 / 6.497  |
| M1, registered I_P form (extra row) | 2.061 / 1.728  | 1.903 / 1.345  | 8.642 / 6.828  | 7.964 / 5.274  |
| known level, 5 vol%                 | 2.082 / 1.781  | 1.816 / 1.551  | 8.684 / 6.793  | 6.745 / 5.049  |
| known level, 9 vol%                 | 2.110 / 1.799  | 1.918 / 1.646  | 8.841 / 7.210  | 7.719 / 6.061  |
| known level, 16 vol%                | 2.057 / 1.724  | 1.901 / 1.567  | 8.673 / 7.104  | 8.200 / 6.218  |
| known level, 23 vol%                | 2.035 / 1.678  | 1.871 / 1.503  | 8.630 / 6.867  | 8.426 / 6.399  |

## Kubelka-Munk copies k1-k4 (pooled over the 4 levels and 3 repeats)

| method                              | Cu full-mask   | Cu one-pixel   | Zn full-mask   | Zn one-pixel   |
|:------------------------------------|:---------------|:---------------|:---------------|:---------------|
| label-only                          | 1.956 / 1.600  | 1.765 / 1.300  | 8.374 / 6.300  | 7.660 / 5.300  |
| plain CV+                           | 2.224 / 1.093  | 1.678 / 1.058  | 10.535 / 3.186 | 6.293 / 5.476  |
| reference                           | 1.952 / 1.472  | 1.790 / 1.595  | 8.799 / 4.997  | 6.882 / 6.033  |
| M1                                  | 1.954 / 1.443  | 1.667 / 1.264  | 8.756 / 5.988  | 6.261 / 4.661  |
| A7a                                 | 2.189 / 2.084  | 1.928 / 1.824  | 9.850 / 8.290  | 7.310 / 6.609  |
| A7b                                 | 1.994 / 1.334  | 1.740 / 1.507  | 9.081 / 4.455  | 6.466 / 5.299  |
| M1, registered I_P form (extra row) | 1.939 / 1.541  | 1.625 / 1.351  | 8.724 / 5.860  | 6.192 / 4.396  |
| known level                         | not available  | not available  | not available  | not available  |

**Known level** exists only for the held-out-soil (Lobell) copies: R3 part (a) (registration A10.3). A10 computed no known-level method for the delivered plots or the K-M copies, so those cells read "not available".

**Known-level scores are derived.** A10 saved only their ratios. The ratio to label-only is the sum of the known-level scores divided by the sum of the label-only scores over the same rows, and every plot has the same number of rows (4 soils x 3 repeats). Therefore mean IS(known level) = `is_ratio_label_only` x mean IS(label-only) of the cell, exactly. The widths come straight from `r3_known_level.csv`.

## Checks

**Check 1.** IS(method) / IS(label-only) from the mg/kg values, against the saved ratio (`is_ratio_label_only`). The manuscript's Table 6 is not in this repository, so the comparison is with the saved A10 ratios that Table 6 reports. For the known-level rows the check is circular, because their score is derived from that ratio.

- Independent rows: 72/72 equal at 2 decimals; largest difference 1.3e-15.

| set     | method                              | cell         |   ratio_from_mgkg |   saved_ratio |   abs_diff | same_2dp   | kind                                  |
|:--------|:------------------------------------|:-------------|------------------:|--------------:|-----------:|:-----------|:--------------------------------------|
| obs     | plain CV+                           | Cu full-mask |            0.7542 |        0.7542 |    3.3e-16 | True       | independent (IS / IS)                 |
| obs     | plain CV+                           | Cu one-pixel |            0.8511 |        0.8511 |    1.1e-16 | True       | independent (IS / IS)                 |
| obs     | plain CV+                           | Zn full-mask |            0.6199 |        0.6199 |    2.2e-16 | True       | independent (IS / IS)                 |
| obs     | plain CV+                           | Zn one-pixel |            0.7413 |        0.7413 |    0       | True       | independent (IS / IS)                 |
| obs     | reference                           | Cu full-mask |            0.7077 |        0.7077 |    2.2e-16 | True       | independent (IS / IS)                 |
| obs     | reference                           | Cu one-pixel |            0.794  |        0.794  |    1.1e-16 | True       | independent (IS / IS)                 |
| obs     | reference                           | Zn full-mask |            0.5578 |        0.5578 |    0       | True       | independent (IS / IS)                 |
| obs     | reference                           | Zn one-pixel |            0.6482 |        0.6482 |    0       | True       | independent (IS / IS)                 |
| obs     | M1                                  | Cu full-mask |            0.7257 |        0.7257 |    3.3e-16 | True       | independent (IS / IS)                 |
| obs     | M1                                  | Cu one-pixel |            0.7877 |        0.7877 |    2.2e-16 | True       | independent (IS / IS)                 |
| obs     | M1                                  | Zn full-mask |            0.5886 |        0.5886 |    1.1e-16 | True       | independent (IS / IS)                 |
| obs     | M1                                  | Zn one-pixel |            0.6748 |        0.6748 |    0       | True       | independent (IS / IS)                 |
| obs     | A7a                                 | Cu full-mask |            0.8031 |        0.8031 |    3.3e-16 | True       | independent (IS / IS)                 |
| obs     | A7a                                 | Cu one-pixel |            0.8205 |        0.8205 |    1.1e-16 | True       | independent (IS / IS)                 |
| obs     | A7a                                 | Zn full-mask |            0.7451 |        0.7451 |    2.2e-16 | True       | independent (IS / IS)                 |
| obs     | A7a                                 | Zn one-pixel |            0.649  |        0.649  |    0       | True       | independent (IS / IS)                 |
| obs     | A7b                                 | Cu full-mask |            0.7089 |        0.7089 |    3.3e-16 | True       | independent (IS / IS)                 |
| obs     | A7b                                 | Cu one-pixel |            0.803  |        0.803  |    1.1e-16 | True       | independent (IS / IS)                 |
| obs     | A7b                                 | Zn full-mask |            0.5632 |        0.5632 |    1.1e-16 | True       | independent (IS / IS)                 |
| obs     | A7b                                 | Zn one-pixel |            0.6578 |        0.6578 |    1.1e-16 | True       | independent (IS / IS)                 |
| obs     | M1, registered I_P form (extra row) | Cu full-mask |            0.7089 |        0.7089 |    3.3e-16 | True       | independent (IS / IS)                 |
| obs     | M1, registered I_P form (extra row) | Cu one-pixel |            0.7786 |        0.7786 |    1.1e-16 | True       | independent (IS / IS)                 |
| obs     | M1, registered I_P form (extra row) | Zn full-mask |            0.5614 |        0.5614 |    1.1e-16 | True       | independent (IS / IS)                 |
| obs     | M1, registered I_P form (extra row) | Zn one-pixel |            0.6507 |        0.6507 |    1.1e-16 | True       | independent (IS / IS)                 |
| heldout | plain CV+                           | Cu full-mask |            1.2281 |        1.2281 |    6.7e-16 | True       | independent (IS / IS)                 |
| heldout | plain CV+                           | Cu one-pixel |            1.1327 |        1.1327 |    8.9e-16 | True       | independent (IS / IS)                 |
| heldout | plain CV+                           | Zn full-mask |            1.2712 |        1.2712 |    0       | True       | independent (IS / IS)                 |
| heldout | plain CV+                           | Zn one-pixel |            1.1071 |        1.1071 |    2.2e-16 | True       | independent (IS / IS)                 |
| heldout | reference                           | Cu full-mask |            1.0531 |        1.0531 |    6.7e-16 | True       | independent (IS / IS)                 |
| heldout | reference                           | Cu one-pixel |            1.135  |        1.135  |    6.7e-16 | True       | independent (IS / IS)                 |
| heldout | reference                           | Zn full-mask |            1.0322 |        1.0322 |    2.2e-16 | True       | independent (IS / IS)                 |
| heldout | reference                           | Zn one-pixel |            1.1085 |        1.1085 |    2.2e-16 | True       | independent (IS / IS)                 |
| heldout | M1                                  | Cu full-mask |            1.0557 |        1.0557 |    4.4e-16 | True       | independent (IS / IS)                 |
| heldout | M1                                  | Cu one-pixel |            1.0694 |        1.0694 |    1.3e-15 | True       | independent (IS / IS)                 |
| heldout | M1                                  | Zn full-mask |            1.0342 |        1.0342 |    4.4e-16 | True       | independent (IS / IS)                 |
| heldout | M1                                  | Zn one-pixel |            1.0251 |        1.0251 |    0       | True       | independent (IS / IS)                 |
| heldout | A7a                                 | Cu full-mask |            1.2359 |        1.2359 |    0       | True       | independent (IS / IS)                 |
| heldout | A7a                                 | Cu one-pixel |            1.2466 |        1.2466 |    1.1e-15 | True       | independent (IS / IS)                 |
| heldout | A7a                                 | Zn full-mask |            1.2275 |        1.2275 |    2.2e-16 | True       | independent (IS / IS)                 |
| heldout | A7a                                 | Zn one-pixel |            1.1757 |        1.1757 |    0       | True       | independent (IS / IS)                 |
| heldout | A7b                                 | Cu full-mask |            1.0604 |        1.0604 |    4.4e-16 | True       | independent (IS / IS)                 |
| heldout | A7b                                 | Cu one-pixel |            1.0983 |        1.0983 |    1.1e-15 | True       | independent (IS / IS)                 |
| heldout | A7b                                 | Zn full-mask |            1.0625 |        1.0625 |    4.4e-16 | True       | independent (IS / IS)                 |
| heldout | A7b                                 | Zn one-pixel |            1.0298 |        1.0298 |    2.2e-16 | True       | independent (IS / IS)                 |
| heldout | M1, registered I_P form (extra row) | Cu full-mask |            1.0541 |        1.0541 |    2.2e-16 | True       | independent (IS / IS)                 |
| heldout | M1, registered I_P form (extra row) | Cu one-pixel |            1.0782 |        1.0782 |    8.9e-16 | True       | independent (IS / IS)                 |
| heldout | M1, registered I_P form (extra row) | Zn full-mask |            1.032  |        1.032  |    4.4e-16 | True       | independent (IS / IS)                 |
| heldout | M1, registered I_P form (extra row) | Zn one-pixel |            1.0397 |        1.0397 |    2.2e-16 | True       | independent (IS / IS)                 |
| heldout | known level 5 vol%                  | Cu full-mask |            1.0646 |        1.0646 |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 5 vol%                  | Cu one-pixel |            1.0289 |        1.0289 |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 5 vol%                  | Zn full-mask |            1.037  |        1.037  |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 5 vol%                  | Zn one-pixel |            0.8806 |        0.8806 |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 9 vol%                  | Cu full-mask |            1.0792 |        1.0792 |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 9 vol%                  | Cu one-pixel |            1.0864 |        1.0864 |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 9 vol%                  | Zn full-mask |            1.0557 |        1.0557 |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 9 vol%                  | Zn one-pixel |            1.0077 |        1.0077 |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 16 vol%                 | Cu full-mask |            1.0518 |        1.0518 |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 16 vol%                 | Cu one-pixel |            1.0772 |        1.0772 |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 16 vol%                 | Zn full-mask |            1.0357 |        1.0357 |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 16 vol%                 | Zn one-pixel |            1.0705 |        1.0705 |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 23 vol%                 | Cu full-mask |            1.0406 |        1.0406 |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 23 vol%                 | Cu one-pixel |            1.0599 |        1.0599 |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 23 vol%                 | Zn full-mask |            1.0306 |        1.0306 |    0       | True       | circular (IS derived from this ratio) |
| heldout | known level 23 vol%                 | Zn one-pixel |            1.1001 |        1.1001 |    0       | True       | circular (IS derived from this ratio) |
| km      | plain CV+                           | Cu full-mask |            1.1372 |        1.1372 |    2.2e-16 | True       | independent (IS / IS)                 |
| km      | plain CV+                           | Cu one-pixel |            0.9508 |        0.9508 |    6.7e-16 | True       | independent (IS / IS)                 |
| km      | plain CV+                           | Zn full-mask |            1.258  |        1.258  |    4.4e-16 | True       | independent (IS / IS)                 |
| km      | plain CV+                           | Zn one-pixel |            0.8216 |        0.8216 |    0       | True       | independent (IS / IS)                 |
| km      | reference                           | Cu full-mask |            0.998  |        0.998  |    0       | True       | independent (IS / IS)                 |
| km      | reference                           | Cu one-pixel |            1.0141 |        1.0141 |    6.7e-16 | True       | independent (IS / IS)                 |
| km      | reference                           | Zn full-mask |            1.0508 |        1.0508 |    0       | True       | independent (IS / IS)                 |
| km      | reference                           | Zn one-pixel |            0.8985 |        0.8985 |    1.1e-16 | True       | independent (IS / IS)                 |
| km      | M1                                  | Cu full-mask |            0.999  |        0.999  |    3.3e-16 | True       | independent (IS / IS)                 |
| km      | M1                                  | Cu one-pixel |            0.9447 |        0.9447 |    8.9e-16 | True       | independent (IS / IS)                 |
| km      | M1                                  | Zn full-mask |            1.0456 |        1.0456 |    2.2e-16 | True       | independent (IS / IS)                 |
| km      | M1                                  | Zn one-pixel |            0.8174 |        0.8174 |    2.2e-16 | True       | independent (IS / IS)                 |
| km      | A7a                                 | Cu full-mask |            1.1192 |        1.1192 |    2.2e-16 | True       | independent (IS / IS)                 |
| km      | A7a                                 | Cu one-pixel |            1.0921 |        1.0921 |    6.7e-16 | True       | independent (IS / IS)                 |
| km      | A7a                                 | Zn full-mask |            1.1762 |        1.1762 |    2.2e-16 | True       | independent (IS / IS)                 |
| km      | A7a                                 | Zn one-pixel |            0.9543 |        0.9543 |    1.1e-16 | True       | independent (IS / IS)                 |
| km      | A7b                                 | Cu full-mask |            1.0195 |        1.0195 |    2.2e-16 | True       | independent (IS / IS)                 |
| km      | A7b                                 | Cu one-pixel |            0.9858 |        0.9858 |    8.9e-16 | True       | independent (IS / IS)                 |
| km      | A7b                                 | Zn full-mask |            1.0843 |        1.0843 |    2.2e-16 | True       | independent (IS / IS)                 |
| km      | A7b                                 | Zn one-pixel |            0.8442 |        0.8442 |    1.1e-16 | True       | independent (IS / IS)                 |
| km      | M1, registered I_P form (extra row) | Cu full-mask |            0.9915 |        0.9915 |    4.4e-16 | True       | independent (IS / IS)                 |
| km      | M1, registered I_P form (extra row) | Cu one-pixel |            0.9208 |        0.9208 |    6.7e-16 | True       | independent (IS / IS)                 |
| km      | M1, registered I_P form (extra row) | Zn full-mask |            1.0418 |        1.0418 |    0       | True       | independent (IS / IS)                 |
| km      | M1, registered I_P form (extra row) | Zn one-pixel |            0.8084 |        0.8084 |    0       | True       | independent (IS / IS)                 |

**Check 2.** Reference / label-only on the delivered plots must fall in 0.56-0.79.

| cell         |   ratio |   ratio_2dp | inside_raw   | inside_at_2dp   |
|:-------------|--------:|------------:|:-------------|:----------------|
| Cu full-mask |  0.7077 |        0.71 | True         | True            |
| Cu one-pixel |  0.794  |        0.79 | False        | True            |
| Zn full-mask |  0.5578 |        0.56 | False        | True            |
| Zn one-pixel |  0.6482 |        0.65 | True         | True            |

## Sources

Files are in `results/v0.16/a10/20261218_141906/`. A line number counts the CSV header as line 1.

| set     | method                              | cell         |   mean_IS_mgkg |   median_width_mgkg | source                                                                                                           |
|:--------|:------------------------------------|:-------------|---------------:|--------------------:|:-----------------------------------------------------------------------------------------------------------------|
| obs     | label-only                          | Cu full-mask |         1.9555 |              1.6    | r1_label_only_interval.csv:2 (mean_iscore_mgkg, median_width_mgkg)                                               |
| obs     | label-only                          | Cu one-pixel |         1.7651 |              1.3    | r1_label_only_interval.csv:3 (mean_iscore_mgkg, median_width_mgkg)                                               |
| obs     | label-only                          | Zn full-mask |         8.3743 |              6.3    | r1_label_only_interval.csv:4 (mean_iscore_mgkg, median_width_mgkg)                                               |
| obs     | label-only                          | Zn one-pixel |         7.6597 |              5.3    | r1_label_only_interval.csv:5 (mean_iscore_mgkg, median_width_mgkg)                                               |
| obs     | plain CV+                           | Cu full-mask |         1.4748 |              1.0653 | r1_methods_vs_label_only.csv:34 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | plain CV+                           | Cu one-pixel |         1.5022 |              1.0481 | r1_methods_vs_label_only.csv:35 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | plain CV+                           | Zn full-mask |         5.1914 |              3.6458 | r1_methods_vs_label_only.csv:82 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | plain CV+                           | Zn one-pixel |         5.6778 |              5.3471 | r1_methods_vs_label_only.csv:83 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | reference                           | Cu full-mask |         1.384  |              0.972  | r1_methods_vs_label_only.csv:36 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | reference                           | Cu one-pixel |         1.4015 |              1.0501 | r1_methods_vs_label_only.csv:37 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | reference                           | Zn full-mask |         4.6715 |              3.4579 | r1_methods_vs_label_only.csv:84 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | reference                           | Zn one-pixel |         4.9652 |              3.3546 | r1_methods_vs_label_only.csv:85 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | M1                                  | Cu full-mask |         1.4191 |              1.0978 | r1_methods_vs_label_only.csv:46 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | M1                                  | Cu one-pixel |         1.3903 |              0.9807 | r1_methods_vs_label_only.csv:47 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | M1                                  | Zn full-mask |         4.9293 |              4.0487 | r1_methods_vs_label_only.csv:94 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | M1                                  | Zn one-pixel |         5.1688 |              2.8161 | r1_methods_vs_label_only.csv:95 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | A7a                                 | Cu full-mask |         1.5705 |              1.3763 | r1_methods_vs_label_only.csv:38 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | A7a                                 | Cu one-pixel |         1.4481 |              1.2072 | r1_methods_vs_label_only.csv:39 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | A7a                                 | Zn full-mask |         6.2394 |              5.5193 | r1_methods_vs_label_only.csv:86 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | A7a                                 | Zn one-pixel |         4.9713 |              3.7055 | r1_methods_vs_label_only.csv:87 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | A7b                                 | Cu full-mask |         1.3864 |              0.9545 | r1_methods_vs_label_only.csv:40 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | A7b                                 | Cu one-pixel |         1.4173 |              1.0531 | r1_methods_vs_label_only.csv:41 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | A7b                                 | Zn full-mask |         4.7161 |              3.5167 | r1_methods_vs_label_only.csv:88 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | A7b                                 | Zn one-pixel |         5.0384 |              3.3657 | r1_methods_vs_label_only.csv:89 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | M1, registered I_P form (extra row) | Cu full-mask |         1.3862 |              1.0031 | r1_methods_vs_label_only.csv:48 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | M1, registered I_P form (extra row) | Cu one-pixel |         1.3743 |              0.9989 | r1_methods_vs_label_only.csv:49 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | M1, registered I_P form (extra row) | Zn full-mask |         4.7016 |              3.5684 | r1_methods_vs_label_only.csv:96 (mean_iscore_mgkg, median_width_mgkg)                                            |
| obs     | M1, registered I_P form (extra row) | Zn one-pixel |         4.9842 |              2.9851 | r1_methods_vs_label_only.csv:97 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | label-only                          | Cu full-mask |         1.9555 |              1.6    | r1_label_only_interval.csv:2 (mean_iscore_mgkg, median_width_mgkg)                                               |
| heldout | label-only                          | Cu one-pixel |         1.7651 |              1.3    | r1_label_only_interval.csv:3 (mean_iscore_mgkg, median_width_mgkg)                                               |
| heldout | label-only                          | Zn full-mask |         8.3743 |              6.3    | r1_label_only_interval.csv:4 (mean_iscore_mgkg, median_width_mgkg)                                               |
| heldout | label-only                          | Zn one-pixel |         7.6597 |              5.3    | r1_label_only_interval.csv:5 (mean_iscore_mgkg, median_width_mgkg)                                               |
| heldout | plain CV+                           | Cu full-mask |         2.4015 |              1.1394 | r1_methods_vs_label_only.csv:2 (mean_iscore_mgkg, median_width_mgkg)                                             |
| heldout | plain CV+                           | Cu one-pixel |         1.9994 |              1.1325 | r1_methods_vs_label_only.csv:3 (mean_iscore_mgkg, median_width_mgkg)                                             |
| heldout | plain CV+                           | Zn full-mask |        10.6451 |              3.7636 | r1_methods_vs_label_only.csv:50 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | plain CV+                           | Zn one-pixel |         8.4803 |              4.6372 | r1_methods_vs_label_only.csv:51 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | reference                           | Cu full-mask |         2.0594 |              1.6673 | r1_methods_vs_label_only.csv:4 (mean_iscore_mgkg, median_width_mgkg)                                             |
| heldout | reference                           | Cu one-pixel |         2.0033 |              1.8842 | r1_methods_vs_label_only.csv:5 (mean_iscore_mgkg, median_width_mgkg)                                             |
| heldout | reference                           | Zn full-mask |         8.6444 |              5.8303 | r1_methods_vs_label_only.csv:52 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | reference                           | Zn one-pixel |         8.4905 |              7.898  | r1_methods_vs_label_only.csv:53 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | M1                                  | Cu full-mask |         2.0645 |              1.6945 | r1_methods_vs_label_only.csv:14 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | M1                                  | Cu one-pixel |         1.8875 |              1.5533 | r1_methods_vs_label_only.csv:15 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | M1                                  | Zn full-mask |         8.6608 |              6.8472 | r1_methods_vs_label_only.csv:62 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | M1                                  | Zn one-pixel |         7.852  |              5.8059 | r1_methods_vs_label_only.csv:63 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | A7a                                 | Cu full-mask |         2.4168 |              2.3561 | r1_methods_vs_label_only.csv:6 (mean_iscore_mgkg, median_width_mgkg)                                             |
| heldout | A7a                                 | Cu one-pixel |         2.2002 |              2.1572 | r1_methods_vs_label_only.csv:7 (mean_iscore_mgkg, median_width_mgkg)                                             |
| heldout | A7a                                 | Zn full-mask |        10.2792 |              9.6923 | r1_methods_vs_label_only.csv:54 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | A7a                                 | Zn one-pixel |         9.0058 |              8.6158 | r1_methods_vs_label_only.csv:55 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | A7b                                 | Cu full-mask |         2.0737 |              1.5194 | r1_methods_vs_label_only.csv:8 (mean_iscore_mgkg, median_width_mgkg)                                             |
| heldout | A7b                                 | Cu one-pixel |         1.9387 |              1.7668 | r1_methods_vs_label_only.csv:9 (mean_iscore_mgkg, median_width_mgkg)                                             |
| heldout | A7b                                 | Zn full-mask |         8.8977 |              5.1885 | r1_methods_vs_label_only.csv:56 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | A7b                                 | Zn one-pixel |         7.8878 |              6.4969 | r1_methods_vs_label_only.csv:57 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | M1, registered I_P form (extra row) | Cu full-mask |         2.0612 |              1.7276 | r1_methods_vs_label_only.csv:16 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | M1, registered I_P form (extra row) | Cu one-pixel |         1.903  |              1.3454 | r1_methods_vs_label_only.csv:17 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | M1, registered I_P form (extra row) | Zn full-mask |         8.6422 |              6.8282 | r1_methods_vs_label_only.csv:64 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | M1, registered I_P form (extra row) | Zn one-pixel |         7.9641 |              5.2745 | r1_methods_vs_label_only.csv:65 (mean_iscore_mgkg, median_width_mgkg)                                            |
| heldout | known level 5 vol%                  | Cu full-mask |         2.0818 |              1.7811 | r3_known_level.csv:2 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:2; median_width_mgkg)  |
| heldout | known level 5 vol%                  | Cu one-pixel |         1.816  |              1.5511 | r3_known_level.csv:6 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:3; median_width_mgkg)  |
| heldout | known level 5 vol%                  | Zn full-mask |         8.6838 |              6.7928 | r3_known_level.csv:10 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:4; median_width_mgkg) |
| heldout | known level 5 vol%                  | Zn one-pixel |         6.7449 |              5.0491 | r3_known_level.csv:14 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:5; median_width_mgkg) |
| heldout | known level 9 vol%                  | Cu full-mask |         2.1103 |              1.7987 | r3_known_level.csv:3 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:2; median_width_mgkg)  |
| heldout | known level 9 vol%                  | Cu one-pixel |         1.9175 |              1.6462 | r3_known_level.csv:7 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:3; median_width_mgkg)  |
| heldout | known level 9 vol%                  | Zn full-mask |         8.8406 |              7.2095 | r3_known_level.csv:11 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:4; median_width_mgkg) |
| heldout | known level 9 vol%                  | Zn one-pixel |         7.7186 |              6.0612 | r3_known_level.csv:15 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:5; median_width_mgkg) |
| heldout | known level 16 vol%                 | Cu full-mask |         2.0568 |              1.7242 | r3_known_level.csv:4 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:2; median_width_mgkg)  |
| heldout | known level 16 vol%                 | Cu one-pixel |         1.9014 |              1.5666 | r3_known_level.csv:8 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:3; median_width_mgkg)  |
| heldout | known level 16 vol%                 | Zn full-mask |         8.6734 |              7.1038 | r3_known_level.csv:12 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:4; median_width_mgkg) |
| heldout | known level 16 vol%                 | Zn one-pixel |         8.1997 |              6.2177 | r3_known_level.csv:16 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:5; median_width_mgkg) |
| heldout | known level 23 vol%                 | Cu full-mask |         2.035  |              1.678  | r3_known_level.csv:5 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:2; median_width_mgkg)  |
| heldout | known level 23 vol%                 | Cu one-pixel |         1.8707 |              1.5029 | r3_known_level.csv:9 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:3; median_width_mgkg)  |
| heldout | known level 23 vol%                 | Zn full-mask |         8.6303 |              6.867  | r3_known_level.csv:13 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:4; median_width_mgkg) |
| heldout | known level 23 vol%                 | Zn one-pixel |         8.4262 |              6.3993 | r3_known_level.csv:17 (is_ratio_label_only x label-only mean IS r1_label_only_interval.csv:5; median_width_mgkg) |
| km      | label-only                          | Cu full-mask |         1.9555 |              1.6    | r1_label_only_interval.csv:2 (mean_iscore_mgkg, median_width_mgkg)                                               |
| km      | label-only                          | Cu one-pixel |         1.7651 |              1.3    | r1_label_only_interval.csv:3 (mean_iscore_mgkg, median_width_mgkg)                                               |
| km      | label-only                          | Zn full-mask |         8.3743 |              6.3    | r1_label_only_interval.csv:4 (mean_iscore_mgkg, median_width_mgkg)                                               |
| km      | label-only                          | Zn one-pixel |         7.6597 |              5.3    | r1_label_only_interval.csv:5 (mean_iscore_mgkg, median_width_mgkg)                                               |
| km      | plain CV+                           | Cu full-mask |         2.2239 |              1.0926 | r1_methods_vs_label_only.csv:18 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | plain CV+                           | Cu one-pixel |         1.6782 |              1.0577 | r1_methods_vs_label_only.csv:19 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | plain CV+                           | Zn full-mask |        10.5347 |              3.1855 | r1_methods_vs_label_only.csv:66 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | plain CV+                           | Zn one-pixel |         6.2933 |              5.4756 | r1_methods_vs_label_only.csv:67 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | reference                           | Cu full-mask |         1.9516 |              1.4723 | r1_methods_vs_label_only.csv:20 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | reference                           | Cu one-pixel |         1.7899 |              1.5954 | r1_methods_vs_label_only.csv:21 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | reference                           | Zn full-mask |         8.7995 |              4.9974 | r1_methods_vs_label_only.csv:68 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | reference                           | Zn one-pixel |         6.8821 |              6.0327 | r1_methods_vs_label_only.csv:69 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | M1                                  | Cu full-mask |         1.9535 |              1.4429 | r1_methods_vs_label_only.csv:30 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | M1                                  | Cu one-pixel |         1.6675 |              1.2644 | r1_methods_vs_label_only.csv:31 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | M1                                  | Zn full-mask |         8.7561 |              5.9884 | r1_methods_vs_label_only.csv:78 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | M1                                  | Zn one-pixel |         6.2614 |              4.6611 | r1_methods_vs_label_only.csv:79 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | A7a                                 | Cu full-mask |         2.1887 |              2.0836 | r1_methods_vs_label_only.csv:22 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | A7a                                 | Cu one-pixel |         1.9276 |              1.8242 | r1_methods_vs_label_only.csv:23 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | A7a                                 | Zn full-mask |         9.8495 |              8.2901 | r1_methods_vs_label_only.csv:70 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | A7a                                 | Zn one-pixel |         7.3098 |              6.6088 | r1_methods_vs_label_only.csv:71 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | A7b                                 | Cu full-mask |         1.9936 |              1.334  | r1_methods_vs_label_only.csv:24 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | A7b                                 | Cu one-pixel |         1.7401 |              1.5072 | r1_methods_vs_label_only.csv:25 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | A7b                                 | Zn full-mask |         9.0805 |              4.4554 | r1_methods_vs_label_only.csv:72 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | A7b                                 | Zn one-pixel |         6.4664 |              5.2989 | r1_methods_vs_label_only.csv:73 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | M1, registered I_P form (extra row) | Cu full-mask |         1.9389 |              1.541  | r1_methods_vs_label_only.csv:32 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | M1, registered I_P form (extra row) | Cu one-pixel |         1.6253 |              1.3508 | r1_methods_vs_label_only.csv:33 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | M1, registered I_P form (extra row) | Zn full-mask |         8.7242 |              5.8595 | r1_methods_vs_label_only.csv:80 (mean_iscore_mgkg, median_width_mgkg)                                            |
| km      | M1, registered I_P form (extra row) | Zn one-pixel |         6.1925 |              4.3955 | r1_methods_vs_label_only.csv:81 (mean_iscore_mgkg, median_width_mgkg)                                            |

Code that produced these files: hv2bench/scripts/analysis_v16_a10.py (`part_r1`, `part_r3`). Independent re-check of every number: runs/20261218_144324_v16_a10_recheck (19/19 checks). Summary written by hv2bench/scripts/a10_is_mgkg_v16.py.
