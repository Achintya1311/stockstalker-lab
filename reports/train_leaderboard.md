# Train leaderboard (top picks per table)

Train split only (2015 to 2020), the picks a table would publish, ranked by t (how hard the result is to explain by luck). A **candidate** for the provisional rule (SPEC.md section 10) has at least 500 picks, positive edge and positive directional move after costs; it still needs a validation query. Rebuilt by `engine/run_queue.py` on every replay.

Trials recorded: 469. Gate 2's bar at that count: t >= 4.54.

Month rows: four-week holds that overlap week to week; their t is a block t over 8 consecutive pick dates (see each results.md).

| Experiment | Horizon | Side | Picks | Accuracy | Market line | Edge | t | Clears bar | Dir. move | Positive years | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| f13-accel-range-top-day | day | bearish | 7310 | 59.25% | 54.53% | 4.72 | 8.51 | yes | 0.09 | 100.00% | candidate |
| d01c-day | day | bearish | 7304 | 59.30% | 54.56% | 4.74 | 8.41 | yes | 0.08 | 100.00% | candidate |
| e2a-f11-fallback-day | day | bearish | 5442 | 59.78% | 54.54% | 6.38 | 8.34 | yes | 0.06 | 100.00% | candidate |
| consensus-db-v1-day | day | bearish | 7335 | 59.14% | 54.54% | 4.61 | 8.32 | yes | 0.07 | 100.00% | candidate |
| f11-w08-day | day | bearish | 7335 | 59.09% | 54.54% | 4.55 | 8.04 | yes | 0.04 | 100.00% | candidate |
| f11-range-top-fade-day | day | bearish | 7335 | 59.00% | 54.54% | 4.47 | 7.84 | yes | 0.05 | 100.00% | candidate |
| f11-w12-day | day | bearish | 7335 | 58.88% | 54.54% | 4.35 | 7.69 | yes | 0.04 | 100.00% | candidate |
| e2a-d01c-fallback-day | day | bearish | 4996 | 58.97% | 54.43% | 5.97 | 7.44 | yes | 0.06 | 100.00% | candidate |
| f11-w15-day | day | bearish | 7335 | 58.61% | 54.54% | 4.07 | 7.21 | yes | 0.02 | 100.00% | candidate |
| composite-v2-day-bearish-vote-k3-day | day | bearish | 2392 | 62.00% | 54.96% | 8.21 | 7.17 | yes | 0.18 | 100.00% | candidate |
| g-e2a-g3-day | day | bearish | 2749 | 61.55% | 55.09% | 7.71 | 7.13 | yes | 0.13 | 100.00% | candidate |
| composite-v2-day-bearish-boost-w0p5-day | day | bearish | 2767 | 61.62% | 55.08% | 7.57 | 7.04 | yes | 0.13 | 100.00% | candidate |
| composite-v2-day-bearish-vote-k4-day | day | bearish | 1519 | 62.54% | 55.16% | 9.58 | 6.94 | yes | 0.23 | 100.00% | candidate |
| e2a-day | day | bearish | 2767 | 61.44% | 55.08% | 7.46 | 6.92 | yes | 0.13 | 100.00% | candidate |
| composite-v2-day-bearish-vote-k2-day | day | bearish | 2716 | 61.67% | 55.07% | 7.53 | 6.90 | yes | 0.13 | 100.00% | candidate |
| g-e2a-g6-not-day | day | bearish | 2618 | 61.54% | 55.10% | 7.45 | 6.72 | yes | 0.13 | 100.00% | candidate |
| f19-body-volatility-fade-day | day | bearish | 7335 | 58.39% | 54.54% | 3.86 | 6.71 | yes | 0.02 | 100.00% | candidate |
| f11-w06-day | day | bearish | 7335 | 58.34% | 54.54% | 3.80 | 6.70 | yes | 0.03 | 100.00% | candidate |
| composite-v1-day-bearish-day | day | bearish | 1790 | 61.06% | 54.82% | 8.31 | 6.45 | yes | 0.17 | 100.00% | candidate |
| g-e2a-g2-day | day | bearish | 1790 | 61.06% | 54.82% | 8.31 | 6.45 | yes | 0.17 | 100.00% | candidate |
| f03-conditional-reversal-day | day | bearish | 7332 | 58.07% | 54.54% | 3.54 | 6.36 | yes | -0.05 | 100.00% |  |
| composite-v2-day-bearish-g2-cut0p8-day | day | bearish | 2021 | 61.50% | 54.91% | 7.84 | 6.36 | yes | 0.19 | 100.00% | candidate |
| f10-vol-ratio-reversal-day | day | bearish | 7335 | 58.17% | 54.54% | 3.64 | 6.32 | yes | -0.02 | 100.00% |  |
| g-e2a-g5-not-day | day | bearish | 1351 | 63.80% | 55.72% | 9.51 | 6.19 | yes | 0.13 | 100.00% | candidate |
| g-e2a-g8-day | day | bearish | 2257 | 61.85% | 55.18% | 7.13 | 5.98 | yes | 0.14 | 100.00% | candidate |
| f06-trend-acceleration-day | day | bearish | 7292 | 57.97% | 54.54% | 3.35 | 5.96 | yes | -0.01 | 100.00% |  |
| composite-v2-day-bearish-g2-cut0p6-day | day | bearish | 1555 | 60.84% | 54.71% | 8.14 | 5.89 | yes | 0.15 | 83.33% | candidate |
| f02-volume-signed-reversal-day | day | bearish | 7335 | 57.79% | 54.54% | 3.26 | 5.86 | yes | 0.03 | 100.00% | candidate |
| consensus-dbu-v1-day | day | bullish | 7335 | 48.15% | 44.96% | 3.20 | 5.80 | yes | -0.41 | 100.00% |  |
| g-e2a-g10-day | day | bearish | 1048 | 61.64% | 54.63% | 9.07 | 5.40 | yes | 0.17 | 100.00% | candidate |
| a02-extreme-day-reversal-day | day | bearish | 4641 | 58.54% | 54.48% | 4.34 | 5.24 | yes | -0.04 | 100.00% |  |
| g-e2a-g4-day | day | bearish | 1969 | 61.15% | 55.43% | 6.63 | 5.23 | yes | 0.16 | 100.00% | candidate |
| composite-v2-day-bullish-vote-k4-day | day | bullish | 2681 | 50.50% | 45.18% | 5.80 | 5.17 | yes | -0.35 | 100.00% |  |
| e1b-day | day | bearish | 4547 | 58.52% | 54.55% | 4.29 | 5.13 | yes | -0.04 | 100.00% |  |
| t04-q06-fallback-day | day | bullish | 5621 | 48.87% | 44.94% | 3.85 | 5.12 | yes | -0.42 | 100.00% |  |
| g-e2a-g1-not-day | day | bearish | 1935 | 61.34% | 55.48% | 6.64 | 5.06 | yes | 0.09 | 100.00% | candidate |
| e3b-a02-low-ivol-day | day | bearish | 2939 | 58.49% | 54.64% | 5.30 | 5.04 | yes | -0.02 | 100.00% |  |
| g-e2a-g1-day | day | bearish | 977 | 62.03% | 54.71% | 8.64 | 4.99 | yes | 0.19 | 100.00% | candidate |
| q06r-wide-bar-wick-day | day | bearish | 7305 | 57.33% | 54.53% | 2.79 | 4.98 | yes | 0.01 | 100.00% | candidate |
| d01c-day | day | bullish | 7334 | 47.49% | 44.96% | 2.54 | 4.71 | yes | -0.51 | 83.33% |  |
| t13-williams-r-day | day | bearish | 6967 | 57.90% | 54.70% | 2.89 | 4.71 | yes | -0.02 | 100.00% |  |
| composite-v1-day-bearish-not-day | day | bearish | 1363 | 60.90% | 54.93% | 7.15 | 4.66 | yes | 0.05 | 100.00% | candidate |
| g-e2a-g2-not-day | day | bearish | 1363 | 60.90% | 54.93% | 7.15 | 4.66 | yes | 0.05 | 100.00% | candidate |
| q07-trend-residual-day | day | bearish | 7317 | 57.24% | 54.55% | 2.66 | 4.61 | yes | -0.02 | 100.00% |  |
| q06-wick-balance-day | day | bullish | 7335 | 47.54% | 44.96% | 2.58 | 4.61 | yes | -0.42 | 100.00% |  |
| f07-high-push-fade-day | day | bearish | 7235 | 57.29% | 54.59% | 2.69 | 4.57 | yes | 0.00 | 100.00% | candidate |
| t27-ibs-day | day | bearish | 7323 | 57.12% | 54.54% | 2.60 | 4.52 |  | -0.02 | 100.00% |  |
| g-t04-g8-not-day | day | bullish | 3631 | 49.16% | 45.17% | 4.37 | 4.51 |  | -0.40 | 100.00% |  |
| g-e2a-g10-not-day | day | bearish | 1457 | 61.70% | 55.85% | 6.73 | 4.48 |  | 0.09 | 80.00% | candidate |
| t06-bollinger-pctb-day | day | bearish | 5509 | 58.07% | 54.94% | 3.35 | 4.39 |  | -0.03 | 100.00% |  |
| composite-v1-day-bullish-day | day | bullish | 1513 | 50.89% | 45.36% | 6.08 | 4.32 |  | -0.37 | 100.00% |  |
| g-t04-g6-not-day | day | bullish | 3659 | 49.19% | 45.13% | 4.08 | 4.29 |  | -0.42 | 100.00% |  |
| g-t04-g9-day | day | bullish | 2075 | 51.08% | 45.39% | 5.12 | 4.09 |  | -0.35 | 100.00% |  |
| a09-gap-fade-day | day | bearish | 4710 | 57.47% | 54.52% | 3.21 | 4.01 |  | 0.03 | 66.67% | candidate |
| composite-v2-day-bullish-boost-w0p5-day | day | bullish | 3952 | 48.99% | 45.17% | 3.65 | 3.99 |  | -0.40 | 100.00% |  |
| f14-trend-switched-fade-day | day | bearish | 6430 | 56.78% | 54.44% | 2.34 | 3.95 |  | 0.01 | 83.33% | candidate |
| g-t04-g3-day | day | bullish | 3768 | 48.94% | 45.12% | 3.71 | 3.93 |  | -0.41 | 100.00% |  |
| e3a-a02-high-ivol-day | day | bearish | 3390 | 58.82% | 54.30% | 3.97 | 3.91 |  | -0.06 | 100.00% |  |
| g-e2a-g5-day | day | bearish | 1063 | 59.27% | 54.12% | 6.77 | 3.91 |  | 0.13 | 100.00% | candidate |
| g-e2a-g4-not-day | day | bearish | 1311 | 60.56% | 54.19% | 6.13 | 3.90 |  | 0.07 | 100.00% | candidate |
| composite-v2-day-bullish-vote-k2-day | day | bullish | 3945 | 48.75% | 45.17% | 3.50 | 3.83 |  | -0.41 | 100.00% |  |
| g-t04-g4-day | day | bullish | 3661 | 48.68% | 45.08% | 3.65 | 3.81 |  | -0.40 | 100.00% |  |
| composite-v2-day-bullish-g9-near0p8-day | day | bullish | 2241 | 51.05% | 45.58% | 4.64 | 3.81 |  | -0.37 | 100.00% |  |
| f14-trend-switched-fade-day | day | bullish | 6245 | 47.33% | 45.02% | 2.38 | 3.80 |  | -0.51 | 100.00% |  |
| t15-adx-regime-day | day | bearish | 6880 | 56.63% | 54.50% | 2.20 | 3.75 |  | -0.06 | 100.00% |  |
| composite-v2-day-bearish-vote-k5-day | day | bearish | 742 | 60.78% | 55.35% | 7.21 | 3.70 |  | 0.18 | 83.33% | candidate |
| t04-connors-rsi2-day | day | bullish | 3952 | 48.61% | 45.17% | 3.37 | 3.69 |  | -0.41 | 100.00% |  |
| g-t04-g7-day | day | bullish | 3904 | 48.82% | 45.13% | 3.40 | 3.69 |  | -0.41 | 100.00% |  |
| h02-idiosyncratic-volatility-day | day | bearish | 7325 | 56.59% | 54.53% | 2.06 | 3.67 |  | 0.06 | 83.33% | candidate |
| composite-v2-day-bullish-vote-k3-day | day | bullish | 3762 | 48.70% | 45.25% | 3.23 | 3.43 |  | -0.40 | 100.00% |  |
| t05c-upcross-fade-day | day | bearish | 4819 | 57.19% | 54.95% | 2.70 | 3.39 |  | -0.06 | 83.33% |  |
| q06r-wide-bar-wick-day | day | bullish | 7300 | 46.84% | 44.96% | 1.88 | 3.32 |  | -0.48 | 100.00% |  |
| t01-sma-crossover-day | day | bearish | 7178 | 56.37% | 54.48% | 1.89 | 3.30 |  | -0.06 | 100.00% |  |
| h02-idiosyncratic-volatility-week | week | bearish | 1545 | 54.76% | 50.91% | 3.84 | 3.27 |  | 0.13 | 100.00% | candidate |
| t26-double-bottom-top-week | week | bearish | 147 | 61.90% | 54.33% | 12.09 | 3.27 |  | 0.67 | 83.33% | too few picks |
| g-t04-g5-not-day | day | bullish | 2067 | 48.28% | 44.58% | 3.98 | 3.22 |  | -0.44 | 100.00% |  |
| t10-nr7-narrow-range-day | day | bullish | 5996 | 46.33% | 44.71% | 2.16 | 3.20 |  | -0.49 | 100.00% |  |
| r02-turtle-soup-day | day | bearish | 3253 | 57.98% | 54.74% | 3.03 | 3.18 |  | -0.06 | 83.33% |  |
| composite-v1-day-bullish-not-day | day | bullish | 3365 | 48.41% | 45.19% | 3.08 | 3.15 |  | -0.44 | 100.00% |  |
| f10-vol-ratio-reversal-day | day | bullish | 7335 | 46.65% | 44.96% | 1.70 | 3.08 |  | -0.54 | 66.67% |  |
| q06-wick-balance-day | day | bearish | 7334 | 56.20% | 54.54% | 1.67 | 2.98 |  | -0.05 | 83.33% |  |
| f15-streak-volume-reversal-week | week | bearish | 1545 | 54.56% | 50.91% | 3.65 | 2.95 |  | 0.23 | 100.00% | candidate |
| a01-weekly-reversal-month | month | bearish | 1518 | 51.98% | 48.43% | 3.77 | 2.94 |  | 0.26 | 100.00% | candidate |
| a01-i01-filter-week | week | bearish | 1274 | 55.34% | 50.76% | 4.17 | 2.89 |  | 0.15 | 100.00% | candidate |
| q01c-thin-volume-fall-week | week | bearish | 1524 | 54.33% | 50.91% | 3.26 | 2.81 |  | 0.12 | 100.00% | candidate |
| g01-residual-momentum-week | week | bearish | 1275 | 54.82% | 50.60% | 4.22 | 2.78 |  | -0.05 | 100.00% |  |
| g-t04-g10-day | day | bullish | 2013 | 47.89% | 44.32% | 3.42 | 2.70 |  | -0.42 | 100.00% |  |
| t04-connors-rsi2-day | day | bearish | 4264 | 57.55% | 54.82% | 2.32 | 2.65 |  | -0.01 | 83.33% |  |
| f06-trend-acceleration-week | week | bearish | 1543 | 54.05% | 50.91% | 3.15 | 2.64 |  | 0.04 | 83.33% | candidate |
| g-t04-g9-not-day | day | bullish | 3152 | 48.26% | 45.13% | 2.61 | 2.59 |  | -0.45 | 100.00% |  |
| t01-sma-crossover-week | week | bearish | 1514 | 54.10% | 50.88% | 3.20 | 2.56 |  | -0.03 | 83.33% |  |
| g-t04-g10-not-day | day | bullish | 1939 | 49.36% | 46.02% | 3.32 | 2.52 |  | -0.41 | 100.00% |  |
| t05c-upcross-fade-week | week | bearish | 1028 | 53.31% | 50.72% | 4.02 | 2.45 |  | 0.24 | 83.33% | candidate |
| g-e2a-g8-not-day | day | bearish | 1009 | 59.07% | 54.50% | 4.41 | 2.42 |  | 0.06 | 100.00% | candidate |
| composite-v2-day-bullish-vote-k5-day | day | bullish | 743 | 48.32% | 43.95% | 4.79 | 2.40 |  | -0.43 | 100.00% |  |
| composite-v2-week-bearish-vote-k4-week | week | bearish | 1388 | 54.25% | 50.95% | 3.36 | 2.39 |  | 0.18 | 83.33% | candidate |
| composite-v2-week-bearish-vote-k2-week | week | bearish | 1538 | 53.90% | 50.91% | 3.20 | 2.37 |  | 0.09 | 83.33% | candidate |
| champion-v1-day | day | bearish | 7171 | 55.84% | 54.48% | 1.37 | 2.37 |  | -0.05 | 100.00% |  |
| r02-turtle-soup-week | week | bearish | 699 | 55.22% | 50.89% | 4.98 | 2.35 |  | 0.02 | 100.00% | candidate |
| composite-v2-day-bullish-g9-near0p9-day | day | bullish | 1702 | 50.00% | 45.29% | 3.27 | 2.35 |  | -0.39 | 100.00% |  |
| composite-v2-week-bullish-vote-k3-week | week | bullish | 1279 | 51.76% | 48.85% | 3.22 | 2.34 |  | -0.52 | 80.00% |  |
| composite-v2-week-bullish-g5-q0p4-week | week | bullish | 770 | 52.21% | 48.24% | 3.96 | 2.33 |  | -0.45 | 100.00% |  |
| t25-heikin-ashi-day | day | bullish | 5113 | 46.06% | 44.64% | 1.85 | 2.32 |  | -0.50 | 83.33% |  |
| composite-v2-week-bearish-vote-k3-week | week | bearish | 1519 | 53.85% | 50.83% | 3.13 | 2.29 |  | 0.19 | 83.33% | candidate |
| f04-open-volume-corr-day | day | bearish | 7335 | 55.79% | 54.54% | 1.25 | 2.28 |  | -0.03 | 83.33% |  |
| f17-close-location-recency-day | day | bearish | 7335 | 55.79% | 54.54% | 1.25 | 2.28 |  | -0.08 | 66.67% |  |
| b5-failed-bearish-week | week | bullish | 305 | 51.80% | 47.01% | 7.05 | 2.26 |  | -0.68 | 100.00% | too few picks |
| e2b-day | day | bearish | 3143 | 56.12% | 54.36% | 2.34 | 2.25 |  | -0.17 | 83.33% |  |
| g-a01-g7-week | week | bearish | 1524 | 53.54% | 50.83% | 3.06 | 2.25 |  | 0.09 | 83.33% | candidate |
| composite-v2-week-bullish-g9-near0p8-week | week | bullish | 1280 | 51.48% | 48.68% | 3.09 | 2.21 |  | -0.47 | 80.00% |  |
| composite-v2-week-bearish-g8-x1p25-week | week | bearish | 1482 | 54.05% | 50.85% | 3.18 | 2.21 |  | 0.28 | 66.67% | candidate |
| t15-adx-regime-week | week | bearish | 1456 | 53.71% | 50.87% | 2.95 | 2.20 |  | 0.02 | 83.33% | candidate |
| f11-w15-day | day | bullish | 7335 | 46.20% | 44.96% | 1.25 | 2.20 |  | -0.55 | 83.33% |  |
| t10-nr4-narrow-range-day | day | bullish | 6633 | 46.01% | 44.79% | 1.34 | 2.19 |  | -0.50 | 83.33% |  |
| composite-v2-week-bearish-vote-k6-week | week | bearish | 435 | 56.32% | 50.54% | 5.88 | 2.14 |  | 0.76 | 66.67% | too few picks |
| composite-v1-week-bearish-week | week | bearish | 1419 | 53.42% | 50.98% | 3.06 | 2.12 |  | 0.24 | 66.67% | candidate |
| g-a01-g8-week | week | bearish | 1419 | 53.42% | 50.98% | 3.06 | 2.12 |  | 0.24 | 66.67% | candidate |
| h02-idiosyncratic-volatility-day | day | bullish | 7325 | 46.14% | 44.96% | 1.18 | 2.10 |  | -0.47 | 83.33% |  |
| g-a01-g2-week | week | bearish | 1482 | 53.64% | 50.90% | 2.78 | 2.08 |  | 0.29 | 66.67% | candidate |
| consensus-wb-v1-week | week | bearish | 1545 | 53.40% | 50.91% | 2.48 | 2.06 |  | 0.15 | 66.67% | candidate |
| consensus-wb-v2-week | week | bearish | 1545 | 53.27% | 50.91% | 2.35 | 2.06 |  | 0.15 | 83.33% | candidate |
| g-a01-g1-week | week | bearish | 1313 | 53.92% | 50.96% | 2.85 | 2.05 |  | 0.03 | 83.33% | candidate |
| composite-v2-week-bearish-boost-w1p0-week | week | bearish | 1538 | 53.45% | 50.91% | 2.74 | 2.04 |  | 0.20 | 83.33% | candidate |
| composite-v1-week-bullish-week | week | bullish | 665 | 51.88% | 48.08% | 3.80 | 2.03 |  | -0.43 | 100.00% |  |
| g-a05b-g5-week | week | bullish | 665 | 51.88% | 48.08% | 3.80 | 2.03 |  | -0.43 | 100.00% |  |
| composite-v2-week-bearish-g2-cut0p6-week | week | bearish | 1479 | 53.48% | 50.90% | 2.63 | 2.02 |  | 0.20 | 83.33% | candidate |
| g03-frog-in-the-pan-week | week | bearish | 1275 | 53.41% | 50.60% | 2.81 | 1.97 |  | -0.44 | 80.00% |  |
| a08-overnight-intraday-tug-day | day | bearish | 7325 | 55.69% | 54.53% | 1.15 | 1.97 |  | -0.04 | 100.00% |  |
| g02-betting-against-beta-week | week | bullish | 1300 | 52.54% | 48.85% | 3.69 | 1.97 |  | -0.40 | 80.00% |  |
| g02-betting-against-beta-week | week | bearish | 1300 | 53.62% | 50.96% | 2.65 | 1.96 |  | 0.01 | 60.00% | candidate |
| g-a01-g6-not-week | week | bearish | 1497 | 53.24% | 50.76% | 2.73 | 1.95 |  | -0.04 | 66.67% |  |
| g-a05b-g6-not-week | week | bullish | 1475 | 51.46% | 49.16% | 2.30 | 1.95 |  | -0.49 | 83.33% |  |
| composite-v2-week-bullish-vote-k1-week | week | bullish | 1475 | 51.46% | 49.16% | 2.30 | 1.90 |  | -0.48 | 100.00% |  |
| r02b-turtle-soup-plus-one-week | week | bullish | 166 | 58.43% | 48.67% | 7.35 | 1.89 |  | 0.99 | 66.67% | too few picks |
| a05b-max-effect-ranked-week | week | bullish | 1475 | 51.39% | 49.16% | 2.23 | 1.86 |  | -0.50 | 83.33% |  |
| a01-weekly-reversal-week | week | bearish | 1538 | 53.19% | 50.91% | 2.48 | 1.83 |  | 0.02 | 83.33% | candidate |
| composite-v2-week-bearish-vote-k1-week | week | bearish | 1538 | 53.19% | 50.91% | 2.48 | 1.83 |  | 0.02 | 83.33% | candidate |
| g-a01-g3-week | week | bearish | 1538 | 53.19% | 50.91% | 2.48 | 1.83 |  | 0.02 | 83.33% | candidate |
| composite-v2-week-bearish-boost-w0p5-week | week | bearish | 1538 | 53.12% | 50.91% | 2.42 | 1.82 |  | 0.12 | 83.33% | candidate |
| g-a05b-g1-week | week | bullish | 1336 | 50.75% | 48.87% | 2.41 | 1.82 |  | -0.65 | 66.67% |  |
| hmm-a05b-week | week | bullish | 500 | 51.80% | 48.07% | 3.73 | 1.81 |  | -0.47 | 100.00% |  |
| g05-residual-reversal-week | week | bearish | 1495 | 53.38% | 50.98% | 2.40 | 1.79 |  | 0.11 | 66.67% | candidate |
| h02-idiosyncratic-volatility-week | week | bullish | 1545 | 51.00% | 48.89% | 2.11 | 1.77 |  | -0.46 | 100.00% |  |
| f09-volume-backed-fall-day | day | bullish | 7235 | 45.96% | 44.99% | 0.96 | 1.75 |  | -0.54 | 83.33% |  |
| composite-v2-week-bearish-boost-w0p25-week | week | bearish | 1538 | 53.06% | 50.91% | 2.35 | 1.73 |  | 0.06 | 83.33% | candidate |
| composite-v2-week-bullish-g5-q0p6-week | week | bullish | 560 | 50.71% | 47.25% | 3.46 | 1.70 |  | -0.47 | 100.00% |  |
| composite-v2-week-bearish-g2-cut0p8-week | week | bearish | 1485 | 53.20% | 50.90% | 2.32 | 1.69 |  | 0.12 | 66.67% | candidate |
| g-a01-g4-not-week | week | bearish | 1316 | 53.50% | 51.07% | 2.39 | 1.69 |  | 0.14 | 66.67% | candidate |
| e1a-day | day | bearish | 406 | 56.90% | 52.80% | 4.31 | 1.68 |  | -0.10 | 83.33% | too few picks |
| d02-stock-pcr-contrarian-week | week | bearish | 661 | 54.31% | 50.91% | 3.75 | 1.68 |  | 0.16 | 66.67% | candidate |
| g01b-residual-momentum-volatile-week | week | bearish | 1275 | 52.94% | 50.60% | 2.34 | 1.67 |  | -0.28 | 60.00% |  |
| f16-position-turnover-corr-day | day | bullish | 7335 | 45.85% | 44.96% | 0.89 | 1.66 |  | -0.54 | 83.33% |  |
| g-t04-g6-day | day | bullish | 1211 | 48.39% | 45.50% | 2.60 | 1.66 |  | -0.40 | 100.00% |  |
| g-a01-g10-week | week | bearish | 713 | 53.44% | 50.67% | 3.22 | 1.66 |  | 0.37 | 66.67% | candidate |
| q05-trend-smoothness-week | week | bearish | 1543 | 52.95% | 50.91% | 2.01 | 1.64 |  | -0.13 | 83.33% |  |
| q07-trend-residual-week | week | bearish | 1544 | 53.04% | 50.91% | 2.16 | 1.64 |  | -0.09 | 100.00% |  |
| g-t04-g5-day | day | bullish | 1709 | 49.44% | 46.17% | 2.36 | 1.64 |  | -0.36 | 100.00% |  |
| conf-min3-day | day | bullish | 3984 | 46.16% | 45.15% | 1.45 | 1.64 |  | -0.49 | 50.00% |  |
| a05b-max-effect-ranked-month | month | bearish | 1455 | 50.45% | 47.90% | 2.55 | 1.63 |  | 0.19 | 66.67% | candidate |
| g-a05b-g10-week | week | bullish | 635 | 51.50% | 48.60% | 2.90 | 1.63 |  | -0.35 | 80.00% |  |
| q02-return-volume-corr-week | week | bearish | 1545 | 52.69% | 50.91% | 1.77 | 1.62 |  | -0.14 | 83.33% |  |
| f11-w08-day | day | bullish | 7335 | 45.85% | 44.96% | 0.89 | 1.61 |  | -0.55 | 83.33% |  |
| composite-v2-week-bullish-boost-w1p0-week | week | bullish | 1475 | 51.19% | 49.16% | 2.03 | 1.60 |  | -0.56 | 83.33% |  |
| t25-heikin-ashi-week | week | bullish | 1102 | 50.45% | 48.37% | 2.74 | 1.59 |  | -0.34 | 50.00% |  |
| f16-position-turnover-corr-day | day | bearish | 7335 | 55.39% | 54.54% | 0.86 | 1.58 |  | -0.09 | 66.67% |  |
| g-e2a-g6-day | day | bearish | 173 | 58.96% | 54.39% | 6.32 | 1.58 |  | 0.10 | 83.33% | too few picks |
| g04-realized-skewness-week | week | bearish | 1545 | 52.75% | 50.91% | 1.84 | 1.57 |  | -0.33 | 100.00% |  |
| g01-residual-momentum-week | week | bullish | 1275 | 51.45% | 49.20% | 2.25 | 1.55 |  | -0.51 | 100.00% |  |
| q04-range-extreme-timing-week | week | bearish | 1505 | 52.62% | 50.76% | 1.87 | 1.55 |  | -0.20 | 83.33% |  |
| composite-v2-week-bullish-vote-k2-week | week | bullish | 1370 | 50.95% | 48.75% | 2.01 | 1.54 |  | -0.49 | 100.00% |  |
| q07-trend-residual-day | day | bullish | 7324 | 45.78% | 44.95% | 0.87 | 1.52 |  | -0.56 | 50.00% |  |
| q03-up-day-balance-week | week | bearish | 1545 | 52.88% | 50.91% | 1.97 | 1.51 |  | -0.09 | 66.67% |  |
| t02-golden-death-cross-week | week | bearish | 1355 | 52.99% | 50.93% | 2.05 | 1.50 |  | -0.21 | 66.67% |  |
| m02-leader-pullback-month | month | bullish | 1222 | 54.50% | 52.88% | 2.24 | 1.50 |  | -0.49 | 80.00% |  |
| f08-weighted-reversal-week | week | bullish | 1296 | 51.00% | 48.85% | 2.04 | 1.49 |  | -0.23 | 60.00% |  |
| o05-order-block-weekly-week | week | bullish | 1210 | 50.99% | 49.12% | 1.90 | 1.47 |  | -0.39 | 80.00% |  |
| f11-w12-day | day | bullish | 7335 | 45.77% | 44.96% | 0.81 | 1.46 |  | -0.56 | 83.33% |  |
| composite-v2-week-bullish-boost-w0p5-week | week | bullish | 1475 | 50.98% | 49.16% | 1.82 | 1.44 |  | -0.50 | 66.67% |  |
| g-a05b-g2-not-week | week | bullish | 1334 | 50.00% | 48.82% | 1.59 | 1.41 |  | -0.49 | 66.67% |  |
| t19-obv-divergence-week | week | bearish | 1407 | 53.23% | 50.91% | 1.79 | 1.39 |  | -0.13 | 83.33% |  |
| f11-range-top-fade-day | day | bullish | 7335 | 45.73% | 44.96% | 0.77 | 1.38 |  | -0.56 | 83.33% |  |
| c02-turn-of-month-week | week | bullish | 40 | 62.50% | 50.63% | 11.87 | 1.38 |  | 0.77 | 100.00% | too few picks |
| i01-momentum-score-week | week | bearish | 1300 | 53.00% | 50.96% | 2.04 | 1.37 |  | -0.17 | 100.00% |  |
| g-t04-g3-not-day | day | bullish | 1075 | 49.77% | 46.46% | 2.33 | 1.35 |  | -0.42 | 100.00% |  |
| g-a05b-g4-week | week | bullish | 1454 | 50.89% | 49.04% | 1.64 | 1.32 |  | -0.50 | 83.33% |  |
| m01-momentum-12-1-month | month | bullish | 1255 | 56.02% | 53.56% | 2.46 | 1.30 |  | 0.03 | 60.00% | candidate |
| f11-w06-day | day | bullish | 7335 | 45.69% | 44.96% | 0.73 | 1.30 |  | -0.54 | 83.33% |  |
| h03-turnover-variability-week | week | bullish | 1505 | 50.70% | 49.05% | 1.65 | 1.29 |  | -0.34 | 83.33% |  |
| a04-52-week-high-week | week | bullish | 1300 | 50.77% | 48.85% | 1.92 | 1.28 |  | -0.55 | 80.00% |  |
| composite-v2-week-bearish-g5-q0p4-week | week | bearish | 763 | 53.60% | 51.56% | 2.47 | 1.27 |  | 0.06 | 40.00% | candidate |
| g-a05b-g9-week | week | bullish | 1268 | 50.63% | 48.70% | 1.86 | 1.26 |  | -0.52 | 80.00% |  |
| g-t04-g4-not-day | day | bullish | 985 | 48.73% | 44.81% | 2.24 | 1.26 |  | -0.43 | 66.67% |  |
| a06-low-volatility-week | week | bullish | 1458 | 50.55% | 49.10% | 1.55 | 1.24 |  | -0.50 | 66.67% |  |
| composite-v2-week-bullish-boost-w0p25-week | week | bullish | 1475 | 50.64% | 49.16% | 1.48 | 1.24 |  | -0.54 | 66.67% |  |
| composite-v2-week-bearish-g5-q0p6-week | week | bearish | 553 | 54.79% | 52.53% | 2.83 | 1.22 |  | 0.39 | 40.00% | candidate |
| conf-min4-day | day | bearish | 2381 | 54.77% | 54.67% | 1.37 | 1.21 |  | -0.14 | 66.67% |  |
| g-a05b-g6-week | week | bullish | 398 | 50.75% | 49.91% | 3.15 | 1.21 |  | -0.12 | 83.33% | too few picks |
| i02-low-vol-level-week | week | bearish | 1300 | 52.54% | 50.96% | 1.58 | 1.20 |  | -0.02 | 80.00% |  |
| g-a05b-g9-not-week | week | bullish | 1300 | 50.38% | 48.85% | 1.54 | 1.20 |  | -0.40 | 60.00% |  |
| composite-v2-week-bullish-g9-near0p9-week | week | bullish | 1230 | 50.57% | 48.51% | 1.68 | 1.20 |  | -0.56 | 100.00% |  |
| g-a01-g5-not-week | week | bearish | 615 | 52.36% | 49.76% | 2.60 | 1.19 |  | -0.08 | 60.00% |  |
| q03-up-day-balance-day | day | bearish | 7325 | 55.19% | 54.53% | 0.66 | 1.19 |  | -0.12 | 83.33% |  |
| t05-macd-crossover-week | week | bearish | 1008 | 53.27% | 51.11% | 2.02 | 1.19 |  | 0.22 | 66.67% | candidate |
| hmm-a05b-not-week | week | bullish | 800 | 51.25% | 49.33% | 1.92 | 1.18 |  | -0.46 | 80.00% |  |
| t20-volume-breakout-day | day | bearish | 2985 | 55.75% | 54.54% | 1.23 | 1.17 |  | -0.06 | 66.67% |  |
| i02-low-vol-level-week | week | bullish | 1300 | 50.69% | 48.85% | 1.85 | 1.17 |  | -0.33 | 60.00% |  |
| f04-open-volume-corr-day | day | bullish | 7335 | 45.59% | 44.96% | 0.63 | 1.17 |  | -0.49 | 83.33% |  |
| g-a01-g5-week | week | bearish | 658 | 53.65% | 51.72% | 2.42 | 1.16 |  | 0.03 | 80.00% | candidate |
| t06-bollinger-pctb-day | day | bullish | 4239 | 46.71% | 44.76% | 1.04 | 1.14 |  | -0.63 | 66.67% |  |
| g-a05b-g8-not-week | week | bullish | 1475 | 50.51% | 49.16% | 1.35 | 1.13 |  | -0.50 | 83.33% |  |
| t21-minervini-template-week | week | bullish | 1261 | 50.44% | 48.67% | 1.66 | 1.13 |  | -0.73 | 80.00% |  |
| r03-anti-week | week | bearish | 757 | 53.63% | 50.75% | 2.33 | 1.12 |  | -0.23 | 83.33% |  |
| t03-rsi-thresholds-day | day | bearish | 5109 | 56.12% | 54.88% | 0.89 | 1.12 |  | -0.04 | 83.33% |  |
| g-a05b-g10-not-week | week | bullish | 720 | 51.11% | 49.11% | 2.00 | 1.12 |  | -0.63 | 83.33% |  |
| composite-v2-week-bearish-g8-x2p0-week | week | bearish | 1197 | 51.88% | 51.00% | 1.83 | 1.11 |  | 0.06 | 66.67% | candidate |
| e3b-a02-low-ivol-day | day | bullish | 2133 | 47.54% | 45.39% | 1.41 | 1.11 |  | -0.53 | 83.33% |  |
| m01-momentum-12-1-month | month | bearish | 1255 | 48.76% | 46.32% | 2.44 | 1.10 |  | -0.80 | 80.00% |  |
| o03-trend-confirmed-day | day | bearish | 4508 | 55.08% | 54.42% | 0.90 | 1.08 |  | -0.13 | 66.67% |  |
| composite-v1-week-bearish-not-week | week | bearish | 1533 | 51.99% | 50.91% | 1.41 | 1.07 |  | -0.01 | 83.33% |  |
| g-a01-g8-not-week | week | bearish | 1533 | 51.99% | 50.91% | 1.41 | 1.07 |  | -0.01 | 83.33% |  |
| g03-frog-in-the-pan-week | week | bullish | 1275 | 50.67% | 49.20% | 1.47 | 1.03 |  | -0.48 | 60.00% |  |
| composite-v2-week-bullish-vote-k6-week | week | bullish | 29 | 55.17% | 46.11% | 8.43 | 1.03 |  | 1.94 | 80.00% | too few picks |
| t23-rs-rating-week | week | bearish | 1300 | 52.38% | 50.96% | 1.42 | 1.03 |  | -0.21 | 60.00% |  |
| f07-high-push-fade-day | day | bullish | 6982 | 45.55% | 44.92% | 0.61 | 1.02 |  | -0.55 | 66.67% |  |
| t03-rsi-thresholds-week | week | bearish | 1099 | 51.87% | 51.07% | 1.72 | 1.02 |  | -0.06 | 66.67% |  |
| a07c-volume-fade-week | week | bearish | 1510 | 52.19% | 50.84% | 1.34 | 1.00 |  | 0.03 | 66.67% | candidate |
| composite-v2-week-bullish-g2-cut0p6-week | week | bullish | 1475 | 50.44% | 49.16% | 1.28 | 1.00 |  | -0.54 | 66.67% |  |
| c03-pre-holiday-day | day | bearish | 300 | 57.33% | 55.13% | 2.21 | 0.99 |  | 0.01 | 60.00% | too few picks |
| h03-turnover-variability-week | week | bearish | 1505 | 51.89% | 50.76% | 1.14 | 0.97 |  | 0.05 | 66.67% | candidate |
| composite-v2-week-bearish-vote-k5-week | week | bearish | 965 | 54.09% | 51.12% | 1.82 | 0.95 |  | 0.31 | 66.67% | candidate |
| composite-v2-week-bullish-g8-x1p25-week | week | bullish | 1443 | 50.38% | 49.15% | 1.24 | 0.95 |  | -0.58 | 83.33% |  |
| o01-retest-day | day | bearish | 5641 | 54.85% | 54.31% | 0.66 | 0.95 |  | -0.12 | 50.00% |  |
| composite-v2-week-bullish-g2-cut0p8-week | week | bullish | 1475 | 50.31% | 49.16% | 1.14 | 0.92 |  | -0.53 | 66.67% |  |
| b5-failed-bearish-day | day | bullish | 1633 | 44.03% | 43.63% | 1.30 | 0.91 |  | -0.54 | 83.33% |  |
| t07-bollinger-squeeze-breakout-week | week | bearish | 10 | 60.00% | 48.72% | 11.28 | 0.91 |  | -0.52 | 83.33% | too few picks |
| g-a05b-g1-not-week | week | bullish | 1339 | 49.89% | 48.87% | 1.09 | 0.91 |  | -0.45 | 50.00% |  |
| g-a05b-g2-week | week | bullish | 1475 | 50.31% | 49.16% | 1.14 | 0.90 |  | -0.57 | 66.67% |  |
| conf-min3-day | day | bearish | 5090 | 54.72% | 54.42% | 0.65 | 0.90 |  | -0.11 | 66.67% |  |
| a04-52-week-high-month | month | bullish | 1280 | 54.84% | 53.02% | 1.82 | 0.89 |  | -0.37 | 80.00% |  |
| g-a05b-g8-week | week | bullish | 1360 | 50.37% | 49.11% | 1.29 | 0.88 |  | -0.63 | 83.33% |  |
| i01-momentum-score-week | week | bullish | 1300 | 50.08% | 48.85% | 1.23 | 0.85 |  | -0.62 | 80.00% |  |
| g-t04-g8-day | day | bullish | 1114 | 49.37% | 45.88% | 1.42 | 0.84 |  | -0.37 | 66.67% |  |
| a09-gap-fade-day | day | bullish | 3065 | 45.51% | 44.58% | 0.87 | 0.83 |  | -0.51 | 66.67% |  |
| f02-volume-signed-reversal-day | day | bullish | 7335 | 45.41% | 44.96% | 0.46 | 0.82 |  | -0.57 | 66.67% |  |
| a07c-volume-fade-week | week | bullish | 1510 | 49.87% | 48.97% | 0.90 | 0.79 |  | -0.52 | 50.00% |  |
| t18-ichimoku-cloud-week | week | bearish | 1405 | 51.81% | 50.67% | 1.06 | 0.78 |  | -0.27 | 50.00% |  |
| t02-golden-death-cross-week | week | bullish | 1355 | 49.96% | 48.87% | 1.09 | 0.77 |  | -0.54 | 50.00% |  |
| f12-trend-pullback-low-week | week | bearish | 1302 | 51.77% | 50.91% | 0.97 | 0.76 |  | -0.10 | 50.00% |  |
| g-a01-g4-week | week | bearish | 1530 | 51.57% | 50.83% | 0.96 | 0.75 |  | -0.06 | 66.67% |  |
| conf-min4-day | day | bullish | 1782 | 44.78% | 45.02% | 0.96 | 0.74 |  | -0.59 | 66.67% |  |
| g-a05b-g4-not-week | week | bullish | 830 | 49.76% | 48.30% | 1.36 | 0.72 |  | -0.44 | 50.00% |  |
| r04-eighty-twenty-week | week | bearish | 907 | 53.25% | 50.65% | 1.33 | 0.71 |  | -0.03 | 50.00% |  |
| t22-vcp-week | week | bullish | 52 | 51.92% | 47.05% | 5.03 | 0.70 |  | -0.32 | 60.00% | too few picks |
| e2b-day | day | bullish | 1853 | 47.71% | 44.91% | 0.88 | 0.65 |  | -0.41 | 50.00% |  |
| g-a01-g10-not-week | week | bearish | 635 | 52.60% | 51.24% | 1.36 | 0.62 |  | -0.47 | 80.00% |  |
| a03-momentum-12-1-week | week | bearish | 1275 | 51.45% | 50.60% | 0.85 | 0.61 |  | -0.26 | 40.00% |  |
| composite-v1-week-bullish-not-week | week | bullish | 615 | 51.06% | 50.05% | 1.01 | 0.57 |  | -0.41 | 40.00% |  |
| g-a05b-g5-not-week | week | bullish | 615 | 51.06% | 50.05% | 1.01 | 0.57 |  | -0.41 | 40.00% |  |
| g-a05b-g7-not-week | week | bullish | 1456 | 50.00% | 49.16% | 0.67 | 0.55 |  | -0.36 | 33.33% |  |
| q03-up-day-balance-week | week | bullish | 1542 | 49.48% | 48.89% | 0.69 | 0.55 |  | -0.58 | 83.33% |  |
| r03-anti-week | week | bullish | 754 | 49.07% | 49.21% | 1.05 | 0.55 |  | -0.30 | 50.00% |  |
| t09-supertrend-day | day | bearish | 7127 | 54.72% | 54.40% | 0.32 | 0.53 |  | -0.05 | 50.00% |  |
| a05b-max-effect-ranked-month | month | bullish | 1455 | 52.85% | 52.00% | 0.85 | 0.53 |  | -0.16 | 50.00% |  |
| r02-turtle-soup-day | day | bullish | 2354 | 46.43% | 44.84% | 0.59 | 0.50 |  | -0.55 | 50.00% |  |
| o04b-no-d01-day | day | bearish | 5641 | 54.44% | 54.31% | 0.33 | 0.47 |  | -0.16 | 50.00% |  |
| r01-holy-grail-week | week | bearish | 891 | 51.63% | 51.06% | 0.89 | 0.47 |  | -0.08 | 66.67% |  |
| f08-weighted-reversal-week | week | bearish | 1297 | 51.43% | 50.96% | 0.58 | 0.44 |  | 0.08 | 60.00% | candidate |
| f05-close-location-change-day | day | bearish | 7333 | 54.77% | 54.54% | 0.23 | 0.42 |  | -0.14 | 33.33% |  |
| o04b-no-d01-day | day | bullish | 6673 | 45.44% | 45.06% | 0.23 | 0.39 |  | -0.58 | 83.33% |  |
| conf-min5-week | week | bearish | 147 | 50.34% | 48.01% | 1.65 | 0.38 |  | -0.90 | 66.67% | too few picks |
| conf-min3-week | week | bearish | 1081 | 50.69% | 50.83% | 0.56 | 0.38 |  | -0.11 | 50.00% |  |
| composite-v2-week-bullish-vote-k5-week | week | bullish | 307 | 45.60% | 45.09% | 1.23 | 0.36 |  | -0.75 | 80.00% | too few picks |
| composite-v2-week-bullish-vote-k4-week | week | bullish | 1028 | 49.51% | 49.02% | 0.58 | 0.36 |  | -0.59 | 40.00% |  |
| g05-residual-reversal-week | week | bullish | 1495 | 49.23% | 48.84% | 0.40 | 0.34 |  | -0.54 | 50.00% |  |
| champion-v1-week | week | bearish | 1515 | 51.29% | 50.88% | 0.41 | 0.33 |  | -0.01 | 50.00% |  |
| f01-body-share-day | day | bearish | 7331 | 54.69% | 54.54% | 0.17 | 0.30 |  | -0.07 | 50.00% |  |
| f13-accel-range-top-day | day | bullish | 7310 | 45.13% | 44.97% | 0.16 | 0.30 |  | -0.60 | 50.00% |  |
| g-a05b-g7-week | week | bullish | 1470 | 49.46% | 49.16% | 0.36 | 0.29 |  | -0.63 | 33.33% |  |
| r02b-turtle-soup-plus-one-week | week | bearish | 195 | 51.28% | 50.40% | 1.02 | 0.26 |  | -0.33 | 50.00% | too few picks |
| o05-order-block-weekly-week | week | bearish | 1088 | 50.18% | 50.45% | 0.32 | 0.21 |  | -0.31 | 60.00% |  |
| e1a-day | day | bullish | 335 | 48.06% | 44.28% | 0.59 | 0.20 |  | -0.47 | 33.33% | too few picks |
| a04-52-week-high-month | month | bearish | 1280 | 47.19% | 46.87% | 0.32 | 0.18 |  | -1.20 | 60.00% |  |
| r03-anti-day | day | bearish | 3496 | 54.46% | 54.48% | 0.16 | 0.17 |  | -0.10 | 50.00% |  |
| t07-bollinger-squeeze-breakout-week | week | bullish | 18 | 44.44% | 45.08% | 1.79 | 0.17 |  | -0.46 | 66.67% | too few picks |
| conf-min5-week | week | bullish | 114 | 49.12% | 50.11% | 0.83 | 0.16 |  | -0.37 | 33.33% | too few picks |
| a03-momentum-12-1-week | week | bullish | 1275 | 49.41% | 49.20% | 0.21 | 0.15 |  | -0.57 | 60.00% |  |
| g-a01-g1-not-week | week | bearish | 1339 | 50.93% | 50.91% | 0.19 | 0.13 |  | -0.11 | 50.00% |  |
| g-a01-g7-not-week | week | bearish | 1480 | 50.34% | 50.88% | 0.16 | 0.13 |  | -0.24 | 50.00% |  |
| o01-retest-week | week | bearish | 1183 | 51.65% | 50.92% | 0.18 | 0.12 |  | -0.11 | 50.00% |  |
| a06-low-volatility-week | week | bearish | 1469 | 50.99% | 50.72% | 0.15 | 0.12 |  | -0.02 | 50.00% |  |
| h05-intermediate-momentum-week | week | bullish | 1300 | 49.00% | 48.85% | 0.15 | 0.12 |  | -0.49 | 60.00% |  |
| conf-min4-week | week | bearish | 520 | 51.35% | 51.79% | 0.26 | 0.11 |  | -0.19 | 66.67% |  |
| q02-return-volume-corr-day | day | bearish | 7325 | 54.58% | 54.53% | 0.05 | 0.09 |  | -0.07 | 50.00% |  |
| h05-intermediate-momentum-week | week | bearish | 1300 | 51.08% | 50.96% | 0.12 | 0.09 |  | -0.31 | 40.00% |  |
| a08-overnight-intraday-tug-day | day | bullish | 7315 | 44.99% | 44.96% | 0.04 | 0.07 |  | -0.51 | 16.67% |  |
| d02-stock-pcr-confirmatory-week | week | bearish | 1246 | 49.76% | 50.75% | 0.04 | 0.03 |  | -0.39 | 50.00% |  |
| t16-parabolic-sar-week | week | bearish | 1440 | 50.69% | 50.68% | 0.01 | 0.01 |  | -0.26 | 33.33% |  |
| o02-oi-confirmed-day | day | bearish | 1982 | 54.34% | 54.67% | 0.01 | 0.01 |  | -0.09 | 50.00% |  |
| g-t04-g7-not-day | day | bullish | 133 | 49.62% | 48.24% | -0.05 | -0.01 |  | -0.38 | 60.00% | too few picks |
| conf-min4-week | week | bullish | 379 | 49.87% | 48.07% | -0.04 | -0.01 |  | -0.53 | 66.67% | too few picks |
| conf-min3-week | week | bullish | 833 | 48.98% | 48.91% | -0.04 | -0.02 |  | -0.30 | 50.00% |  |
| o04a-no-volume-week | week | bearish | 1183 | 51.39% | 50.92% | -0.03 | -0.02 |  | -0.07 | 16.67% |  |
| h04-return-seasonality-week | week | bearish | 1020 | 51.57% | 51.60% | -0.03 | -0.02 |  | -0.16 | 50.00% |  |
| a01-weekly-reversal-week | week | bullish | 1545 | 48.87% | 48.89% | -0.03 | -0.02 |  | -0.51 | 50.00% |  |
| t21-minervini-template-week | week | bearish | 1235 | 51.82% | 51.34% | -0.05 | -0.03 |  | -0.17 | 80.00% |  |
| conf-min5-day | day | bullish | 506 | 43.28% | 44.10% | -0.12 | -0.05 |  | -0.63 | 16.67% |  |
| p02-bollinger-1p5-week | week | bearish | 707 | 51.06% | 52.21% | -0.11 | -0.05 |  | -0.52 | 33.33% |  |
| t05-macd-crossover-day | day | bearish | 4871 | 54.18% | 54.68% | -0.06 | -0.07 |  | -0.04 | 50.00% |  |
| f06-trend-acceleration-week | week | bullish | 1544 | 48.77% | 48.89% | -0.09 | -0.08 |  | -0.56 | 33.33% |  |
| t09-supertrend-week | week | bearish | 1504 | 50.66% | 50.76% | -0.11 | -0.08 |  | -0.14 | 50.00% |  |
| g-a01-g6-week | week | bearish | 920 | 52.28% | 51.58% | -0.15 | -0.09 |  | 0.22 | 50.00% |  |
| t11-inside-bar-day | day | bearish | 6054 | 54.38% | 54.62% | -0.08 | -0.12 |  | -0.11 | 66.67% |  |
| g-a01-g2-not-week | week | bearish | 1338 | 50.60% | 50.91% | -0.18 | -0.13 |  | -0.26 | 33.33% |  |
| g-e2a-g3-not-day | day | bearish | 199 | 52.76% | 53.56% | -0.83 | -0.19 |  | -0.32 | 50.00% | too few picks |
| r01-holy-grail-day | day | bearish | 4100 | 53.95% | 54.63% | -0.18 | -0.20 |  | -0.14 | 66.67% |  |
| t03-rsi-thresholds-week | week | bullish | 1030 | 48.74% | 48.75% | -0.33 | -0.20 |  | -0.41 | 50.00% |  |
| a05-max-effect-week | week | bearish | 1475 | 50.37% | 50.65% | -0.28 | -0.22 |  | -0.37 | 50.00% |  |
| a05b-max-effect-ranked-week | week | bearish | 1475 | 50.37% | 50.65% | -0.28 | -0.22 |  | -0.37 | 50.00% |  |
| q05-trend-smoothness-week | week | bullish | 1529 | 48.66% | 48.89% | -0.33 | -0.24 |  | -0.55 | 50.00% |  |
| d02-stock-pcr-contrarian-week | week | bullish | 1246 | 49.92% | 49.05% | -0.38 | -0.28 |  | -0.28 | 33.33% |  |
| q04-range-extreme-timing-week | week | bullish | 1493 | 48.83% | 49.05% | -0.42 | -0.30 |  | -0.81 | 50.00% |  |
| o04-order-block-composite-week | week | bearish | 1183 | 50.89% | 50.92% | -0.44 | -0.32 |  | -0.06 | 16.67% |  |
| f15-streak-volume-reversal-week | week | bullish | 1545 | 48.48% | 48.89% | -0.42 | -0.32 |  | -0.68 | 16.67% |  |
| r04-eighty-twenty-day | day | bearish | 4175 | 54.23% | 54.76% | -0.29 | -0.33 |  | -0.13 | 66.67% |  |
| a04-52-week-high-week | week | bearish | 1300 | 50.46% | 50.96% | -0.50 | -0.36 |  | -0.34 | 40.00% |  |
| t14-cci-week | week | bullish | 962 | 46.78% | 48.51% | -0.63 | -0.36 |  | -0.50 | 50.00% |  |
| t10-nr4-narrow-range-day | day | bearish | 6586 | 54.43% | 54.61% | -0.23 | -0.37 |  | -0.11 | 50.00% |  |
| t12-stochastic-day | day | bearish | 4748 | 54.65% | 54.78% | -0.31 | -0.40 |  | -0.09 | 50.00% |  |
| t16-parabolic-sar-day | day | bearish | 6830 | 54.20% | 54.44% | -0.23 | -0.40 |  | -0.11 | 50.00% |  |
| conf-min5-day | day | bearish | 702 | 52.42% | 53.79% | -0.93 | -0.44 |  | -0.25 | 33.33% |  |
| q01-price-volume-corr-week | week | bearish | 1478 | 50.20% | 50.95% | -0.58 | -0.44 |  | -0.23 | 16.67% |  |
| r03-anti-day | day | bullish | 3553 | 44.69% | 44.65% | -0.44 | -0.47 |  | -0.50 | 33.33% |  |
| h01-amihud-illiquidity-week | week | bullish | 1545 | 48.35% | 48.89% | -0.54 | -0.47 |  | -0.40 | 50.00% |  |
| h06-downside-beta-week | week | bearish | 1300 | 50.23% | 50.96% | -0.73 | -0.48 |  | -0.15 | 40.00% |  |
| t08-donchian-breakout-55-week | week | bearish | 905 | 50.50% | 50.95% | -0.90 | -0.48 |  | -0.44 | 50.00% |  |
| t23-rs-rating-week | week | bullish | 1300 | 48.15% | 48.85% | -0.69 | -0.49 |  | -0.76 | 40.00% |  |
| t13-williams-r-day | day | bullish | 7046 | 44.64% | 44.92% | -0.28 | -0.49 |  | -0.58 | 50.00% |  |
| o03-trend-confirmed-week | week | bearish | 955 | 50.99% | 51.40% | -0.91 | -0.52 |  | -0.19 | 33.33% |  |
| o04a-no-volume-day | day | bearish | 5641 | 53.57% | 54.31% | -0.37 | -0.53 |  | -0.15 | 33.33% |  |
| o00-placebo-week | week | bullish | 1505 | 48.44% | 49.05% | -0.61 | -0.55 |  | -0.51 | 50.00% |  |
| o03-trend-confirmed-day | day | bullish | 5975 | 44.45% | 44.97% | -0.36 | -0.55 |  | -0.59 | 16.67% |  |
| p01-five-ema-week | week | bearish | 1228 | 50.81% | 51.47% | -0.84 | -0.56 |  | -0.31 | 33.33% |  |
| t11-inside-bar-day | day | bullish | 6231 | 44.97% | 44.90% | -0.37 | -0.56 |  | -0.54 | 16.67% |  |
| t25-heikin-ashi-day | day | bearish | 4997 | 54.31% | 54.26% | -0.44 | -0.57 |  | -0.07 | 50.00% |  |
| t17-keltner-breakout-week | week | bearish | 919 | 50.71% | 51.66% | -1.18 | -0.68 |  | -0.14 | 50.00% |  |
| r04-eighty-twenty-week | week | bullish | 833 | 49.10% | 49.21% | -1.28 | -0.70 |  | -0.37 | 33.33% |  |
| a07-high-volume-premium-week | week | bearish | 1510 | 50.00% | 50.84% | -0.84 | -0.74 |  | -0.14 | 50.00% |  |
| t10-nr7-narrow-range-day | day | bearish | 5756 | 54.57% | 54.60% | -0.55 | -0.79 |  | -0.09 | 16.67% |  |
| f19-body-volatility-fade-day | day | bullish | 7335 | 44.53% | 44.96% | -0.43 | -0.79 |  | -0.62 | 50.00% |  |
| o01-retest-day | day | bullish | 6673 | 44.69% | 45.06% | -0.47 | -0.80 |  | -0.60 | 50.00% |  |
| o04b-no-d01-week | week | bearish | 1183 | 50.04% | 50.92% | -1.12 | -0.81 |  | -0.10 | 16.67% |  |
| h04-return-seasonality-week | week | bullish | 1020 | 46.96% | 48.20% | -1.24 | -0.84 |  | -0.44 | 25.00% |  |
| r01-holy-grail-day | day | bullish | 3598 | 43.97% | 45.02% | -0.80 | -0.85 |  | -0.57 | 33.33% |  |
| f12-trend-pullback-low-week | week | bullish | 1306 | 47.70% | 48.79% | -1.12 | -0.86 |  | -0.59 | 50.00% |  |
| t15-adx-regime-week | week | bullish | 1452 | 47.59% | 48.57% | -1.15 | -0.87 |  | -0.98 | 33.33% |  |
| e1b-day | day | bullish | 3123 | 45.44% | 45.03% | -0.91 | -0.87 |  | -0.63 | 50.00% |  |
| f09-volume-backed-fall-day | day | bearish | 7235 | 54.02% | 54.50% | -0.48 | -0.87 |  | -0.13 | 33.33% |  |
| f06-trend-acceleration-day | day | bullish | 7320 | 44.49% | 44.96% | -0.50 | -0.89 |  | -0.63 | 66.67% |  |
| q03-up-day-balance-day | day | bullish | 7314 | 44.44% | 44.96% | -0.52 | -0.90 |  | -0.60 | 33.33% |  |
| t14-cci-week | week | bearish | 1109 | 49.86% | 51.75% | -1.61 | -0.91 |  | -0.15 | 16.67% |  |
| o04-order-block-composite-day | day | bearish | 5641 | 53.24% | 54.31% | -0.65 | -0.93 |  | -0.18 | 33.33% |  |
| p02-bollinger-1p5-week | week | bullish | 517 | 45.07% | 48.04% | -2.34 | -0.93 |  | -0.77 | 33.33% |  |
| t25-heikin-ashi-week | week | bearish | 1051 | 50.71% | 50.51% | -1.49 | -0.94 |  | -0.03 | 33.33% |  |
| t26-double-bottom-top-week | week | bullish | 209 | 43.06% | 49.11% | -3.51 | -0.94 |  | -0.88 | 66.67% | too few picks |
| q07-trend-residual-week | week | bullish | 1541 | 47.57% | 48.89% | -1.19 | -0.94 |  | -0.77 | 33.33% |  |
| composite-v2-week-bullish-g8-x2p0-week | week | bullish | 975 | 47.18% | 49.00% | -1.74 | -1.00 |  | -0.89 | 50.00% |  |
| t19-obv-divergence-week | week | bullish | 1503 | 47.84% | 48.87% | -1.20 | -1.03 |  | -0.72 | 50.00% |  |
| t15-adx-regime-day | day | bullish | 6891 | 44.26% | 44.93% | -0.64 | -1.04 |  | -0.62 | 50.00% |  |
| a07-high-volume-premium-week | week | bullish | 1510 | 47.55% | 48.97% | -1.42 | -1.06 |  | -0.69 | 33.33% |  |
| p02-bollinger-1p5-day | day | bearish | 3423 | 54.25% | 55.57% | -1.06 | -1.06 |  | -0.16 | 33.33% |  |
| g04-realized-skewness-week | week | bullish | 1545 | 47.70% | 48.89% | -1.19 | -1.06 |  | -0.63 | 16.67% |  |
| a02-extreme-day-reversal-day | day | bullish | 3223 | 45.36% | 44.96% | -1.10 | -1.07 |  | -0.63 | 50.00% |  |
| r04-eighty-twenty-day | day | bullish | 3988 | 43.88% | 44.90% | -0.96 | -1.08 |  | -0.55 | 50.00% |  |
| o03-trend-confirmed-week | week | bullish | 1270 | 47.80% | 48.79% | -1.45 | -1.11 |  | -0.55 | 33.33% |  |
| g-a01-g3-not-week | week | bearish | 831 | 50.66% | 53.04% | -1.76 | -1.12 |  | -0.16 | 16.67% |  |
| e3a-a02-high-ivol-day | day | bullish | 2224 | 44.92% | 45.17% | -1.35 | -1.13 |  | -0.66 | 50.00% |  |
| t18-ichimoku-cloud-week | week | bullish | 1400 | 47.29% | 49.30% | -1.56 | -1.13 |  | -0.66 | 33.33% |  |
| p01-five-ema-day | day | bearish | 5613 | 54.18% | 54.83% | -0.83 | -1.15 |  | -0.13 | 16.67% |  |
| o00-placebo-day | day | bearish | 7125 | 53.73% | 54.40% | -0.65 | -1.20 |  | -0.16 | 16.67% |  |
| f05-close-location-change-day | day | bullish | 7334 | 44.29% | 44.96% | -0.66 | -1.22 |  | -0.60 | 50.00% |  |
| e2a-day | day | bullish | 2149 | 44.25% | 44.20% | -1.58 | -1.25 |  | -0.74 | 33.33% |  |
| t17-keltner-breakout-week | week | bullish | 1054 | 46.77% | 48.47% | -2.20 | -1.25 |  | -0.91 | 16.67% |  |
| r02b-turtle-soup-plus-one-day | day | bullish | 779 | 45.31% | 45.92% | -2.46 | -1.27 |  | -0.58 | 0.00% |  |
| o00-placebo-week | week | bearish | 1500 | 49.20% | 50.76% | -1.48 | -1.27 |  | -0.33 | 50.00% |  |
| o04b-no-d01-week | week | bullish | 1418 | 47.95% | 49.11% | -1.68 | -1.35 |  | -0.48 | 16.67% |  |
| r02b-turtle-soup-plus-one-day | day | bearish | 1037 | 55.16% | 55.68% | -2.23 | -1.37 |  | -0.05 | 16.67% |  |
| t03-rsi-thresholds-day | day | bullish | 4896 | 44.40% | 44.95% | -1.13 | -1.38 |  | -0.59 | 33.33% |  |
| f03-conditional-reversal-day | day | bullish | 7334 | 44.18% | 44.96% | -0.77 | -1.39 |  | -0.66 | 50.00% |  |
| t27-ibs-day | day | bullish | 7330 | 44.19% | 44.96% | -0.78 | -1.41 |  | -0.61 | 16.67% |  |
| t01-sma-crossover-week | week | bullish | 1499 | 47.10% | 48.80% | -1.81 | -1.45 |  | -1.09 | 33.33% |  |
| t26-double-bottom-top-day | day | bearish | 673 | 49.93% | 54.34% | -3.14 | -1.54 |  | -0.02 | 33.33% |  |
| q02-return-volume-corr-week | week | bullish | 1545 | 46.99% | 48.89% | -1.90 | -1.58 |  | -0.51 | 33.33% |  |
| r02-turtle-soup-week | week | bullish | 488 | 44.67% | 49.06% | -4.28 | -1.65 |  | -0.73 | 33.33% | too few picks |
| h01-amihud-illiquidity-week | week | bearish | 1545 | 48.61% | 50.91% | -2.31 | -1.70 |  | -0.27 | 33.33% |  |
| r01-holy-grail-week | week | bullish | 758 | 47.10% | 49.23% | -3.47 | -1.73 |  | -0.47 | 16.67% |  |
| t14-cci-day | day | bearish | 5285 | 53.59% | 54.82% | -1.29 | -1.74 |  | -0.09 | 16.67% |  |
| c02-turn-of-month-week | week | bearish | 885 | 49.15% | 51.87% | -2.72 | -1.74 |  | -0.45 | 25.00% |  |
| o00-placebo-day | day | bullish | 7107 | 44.15% | 45.06% | -0.95 | -1.75 |  | -0.56 | 16.67% |  |
| d02-stock-pcr-confirmatory-week | week | bullish | 661 | 45.54% | 48.88% | -3.99 | -1.76 |  | -0.83 | 16.67% |  |
| t26-double-bottom-top-day | day | bullish | 871 | 40.64% | 44.55% | -3.25 | -1.77 |  | -0.75 | 33.33% |  |
| q02-return-volume-corr-day | day | bullish | 7325 | 43.99% | 44.96% | -0.97 | -1.79 |  | -0.61 | 16.67% |  |
| o04a-no-volume-day | day | bullish | 6673 | 44.04% | 45.06% | -1.08 | -1.79 |  | -0.62 | 16.67% |  |
| t08-donchian-breakout-20-week | week | bearish | 1218 | 48.93% | 50.68% | -2.72 | -1.80 |  | -0.38 | 16.67% |  |
| o01-retest-week | week | bullish | 1418 | 47.39% | 49.11% | -2.21 | -1.86 |  | -0.50 | 16.67% |  |
| o04-order-block-composite-day | day | bullish | 6673 | 43.95% | 45.06% | -1.16 | -1.93 |  | -0.62 | 16.67% |  |
| h06-downside-beta-week | week | bullish | 1300 | 46.15% | 48.85% | -2.69 | -1.95 |  | -0.87 | 40.00% |  |
| p02-bollinger-1p5-day | day | bullish | 2255 | 43.99% | 45.60% | -2.32 | -1.95 |  | -0.61 | 16.67% |  |
| q01-price-volume-corr-day | day | bullish | 7214 | 43.73% | 44.99% | -1.13 | -2.02 |  | -0.61 | 16.67% |  |
| champion-v1-week | week | bullish | 1508 | 45.95% | 48.93% | -2.82 | -2.06 |  | -0.78 | 16.67% |  |
| c01-day-of-week-day | day | bearish | 6900 | 53.25% | 54.39% | -1.15 | -2.07 |  | -0.18 | 33.33% |  |
| b4-put-writing-day | day | bullish | 6820 | 43.83% | 44.86% | -1.27 | -2.12 |  | -0.55 | 33.33% |  |
| p01-five-ema-week | week | bullish | 1066 | 45.22% | 48.80% | -3.69 | -2.35 |  | -0.74 | 0.00% |  |
| o04a-no-volume-week | week | bullish | 1418 | 46.69% | 49.11% | -2.88 | -2.38 |  | -0.73 | 16.67% |  |
| t05-macd-crossover-week | week | bullish | 1028 | 46.60% | 49.08% | -3.90 | -2.39 |  | -0.90 | 16.67% |  |
| t09-supertrend-week | week | bullish | 1498 | 45.99% | 49.05% | -3.18 | -2.39 |  | -0.67 | 16.67% |  |
| o04-order-block-composite-week | week | bullish | 1418 | 46.61% | 49.11% | -2.95 | -2.39 |  | -0.73 | 16.67% |  |
| t01-sma-crossover-day | day | bullish | 7114 | 43.59% | 44.99% | -1.46 | -2.48 |  | -0.67 | 0.00% |  |
| champion-v1-day | day | bullish | 7137 | 43.51% | 45.00% | -1.55 | -2.51 |  | -0.61 | 16.67% |  |
| q01-price-volume-corr-day | day | bearish | 7004 | 52.96% | 54.60% | -1.51 | -2.51 |  | -0.15 | 16.67% |  |
| t24-pivot-points-day | day | bearish | 7322 | 53.02% | 54.54% | -1.47 | -2.60 |  | -0.12 | 16.67% |  |
| t08-donchian-breakout-20-week | week | bullish | 1363 | 45.49% | 48.91% | -3.97 | -2.68 |  | -0.89 | 33.33% |  |
| a01-weekly-reversal-month | month | bullish | 1525 | 47.87% | 51.47% | -3.60 | -2.68 |  | -0.66 | 0.00% |  |
| q01-price-volume-corr-week | week | bullish | 1524 | 45.34% | 48.89% | -3.39 | -2.92 |  | -0.79 | 0.00% |  |
| t16-parabolic-sar-week | week | bullish | 1440 | 45.14% | 49.13% | -3.99 | -2.98 |  | -0.96 | 16.67% |  |
| t14-cci-day | day | bullish | 4552 | 43.41% | 45.02% | -2.44 | -3.02 |  | -0.56 | 0.00% |  |
| t08-donchian-breakout-55-week | week | bullish | 1169 | 44.48% | 48.79% | -5.09 | -3.09 |  | -0.98 | 16.67% |  |
| a10-gap-and-go-day | day | bullish | 1006 | 37.38% | 43.21% | -5.41 | -3.10 |  | -0.81 | 0.00% |  |
| p01-five-ema-day | day | bullish | 4912 | 43.10% | 45.30% | -2.52 | -3.22 |  | -0.63 | 16.67% |  |
| t16-parabolic-sar-day | day | bullish | 6825 | 43.15% | 45.05% | -1.88 | -3.26 |  | -0.61 | 0.00% |  |
| t05-macd-crossover-day | day | bullish | 4819 | 42.04% | 44.54% | -2.86 | -3.59 |  | -0.61 | 16.67% |  |
| t20-volume-breakout-day | day | bullish | 3754 | 41.88% | 44.71% | -3.75 | -4.02 |  | -0.61 | 0.00% |  |
| f17-close-location-recency-day | day | bullish | 7335 | 42.56% | 44.96% | -2.39 | -4.23 |  | -0.70 | 16.67% |  |
| t09-supertrend-day | day | bullish | 7089 | 42.71% | 45.09% | -2.51 | -4.36 |  | -0.67 | 16.67% |  |
| d01-oi-buildup-day | day | bearish | 7334 | 52.06% | 54.54% | -2.48 | -4.59 |  | -0.15 | 0.00% |  |
| o02-oi-confirmed-day | day | bullish | 2421 | 39.98% | 44.54% | -5.15 | -4.60 |  | -0.68 | 16.67% |  |
| f01-body-share-day | day | bullish | 7317 | 42.27% | 44.93% | -2.70 | -4.85 |  | -0.64 | 0.00% |  |
| t12-stochastic-day | day | bullish | 4153 | 42.43% | 44.85% | -4.53 | -5.23 |  | -0.66 | 0.00% |  |
| d01-oi-buildup-day | day | bullish | 7304 | 40.32% | 44.93% | -4.61 | -8.15 |  | -0.75 | 0.00% |  |
| t24-pivot-points-day | day | bullish | 7306 | 39.95% | 44.91% | -4.94 | -8.51 |  | -0.73 | 0.00% |  |
| c03-pre-holiday-day | day | bullish | 5 | 0.00% | 21.54% | -21.54 | n/a |  | -3.24 | 0.00% | too few picks |
