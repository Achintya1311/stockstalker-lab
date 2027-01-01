# HMM_A05B: two-state HMM regime filter on A05B week bullish: diagnosis

Train split (2015-01-01 to 2020-12-31), week horizon, `top` selection (5 picks/table/date) unless noted.
Replays: `experiments/done/hmm-a05b-week/` and its complement `experiments/done/hmm-a05b-not-week/`
(1935f4b). Card: `cards/HMM_A05B.yml`. Intervals and joint tests: `reports/evidence_train.md`
(bd0543b). Rule: fit a two-state Gaussian HMM each pick date to about 299 past equal-weight universe
returns; keep A05B week-bullish picks only when the larger-variance (turbulent) state has probability
above 0.5. `HMM_A05B_NOT` keeps the rest. No verdict until 250 returns exist, so 2015 abstains.
Train results only; nothing here is proven on unseen data.

Caveat recorded on the card before any replay, repeated here because it decides how much a train
number can mean: the plain G5 volatility filter fell to +0.19 on the validation years at its median
threshold, against +3.80 on train. A train pass for a regime filter on this trigger would therefore
be weak evidence. In the event, this filter does not pass on train either.

## Numbers

| Reading | Picks | Dates | Accuracy | Market line | Edge | t | 95% interval | Positive years | Dir. move after costs |
|---|---|---|---|---|---|---|---|---|---|
| HMM_A05B bullish picks (turbulent) | 500 | 100 | 51.80% | 48.07% | +3.73 | +1.81 | +0.11 to +7.27 | 5/5 verdict years | -0.47% |
| HMM_A05B_NOT bullish picks (complement) | 800 | 160 | 51.25% | 49.33% | +1.92 | +1.18 | -1.32 to +5.30 | 4/5 verdict years | -0.46% |
| G_A05B_G5 bullish picks (plain volatility filter) | 665 | 133 | 51.88% | 48.08% | +3.80 | +2.03 | +0.88 to +6.70 | 5/5 verdict years | -0.43% |
| A05B bullish picks (trigger alone) | 1,475 | 295 | 51.39% | 49.16% | +2.23 | +1.86 | -0.10 to +4.70 | 5/6 | -0.50% |

Coverage: HMM_A05B fires on 100 of A05B's 295 train dates (33.9%), and on 100 of the 260 dates where
the HMM gives a verdict at all (38.5%; the complement takes the other 160). The evidence report
puts it at 32% of week dates. Every reading above loses after costs on the directional move.

Per-year top-5 edge:

| Year | HMM_A05B | HMM_A05B_NOT | G_A05B_G5 |
|---|---|---|---|
| 2016 | +4.99 | +6.54 | +7.97 |
| 2017 | +0.03 | +0.21 | +2.29 |
| 2018 | +3.44 | +5.50 | +3.02 |
| 2019 | +4.67 | -2.94 | +4.35 |
| 2020 | +2.00 | +0.74 | +2.41 |

2015 has no HMM verdict. `all` selection: HMM_A05B -0.19 (t -0.43), complement +0.85 (t 2.50), so
across every scored stock the kept dates are the weaker half; the top-five gap does not survive
outside the extreme tail. Joint tests (week/bullish, 113 experiments): SPA p 0.417, StepM names
none, so this cell as a whole clears nothing once snooping is counted.

The HMM mostly agrees with the plain volatility rule, as predicted: 74 of its 100 dates are also
G5 dates. It is a more complicated route to roughly the same dates, with a slightly lower edge.

## Pre-declared rule and prediction

Prediction recorded before the replay: agrees with G5 on most dates and does not beat it. Both
parts held (74% date agreement; +3.73 against +3.80).

Helps only if all three declared conditions hold: **not met.** Each condition fails on its own.

- Train top-5 edge above G_A05B_G5 (+3.80): **fail** (+3.73, short by 0.07 points).
- Beats its own complement in at least 4 of 6 years: **fail.** It beats HMM_A05B_NOT in 2 of the
  5 years with a verdict (2019 and 2020); 2015 has no verdict, so 4 of 6 was never reachable
  from these results. The complement is stronger in 2016, 2017 and 2018.
- Covers at least 40% of A05B dates: **fail** (33.9% of all 295 A05B dates; 38.5% of the 260
  dates with an HMM verdict).

Per the card, the simpler G5 stays. That is a statement about which filter the lab keeps on the
shelf, not evidence that G5 works unseen: its own validation reading was +0.19.

## Where it works and fails

- The filter does lift the trigger on train (+3.73 against A05B alone at +2.23), but so does its
  complement (+1.92 on more dates) and so does the plain volatility rule (+3.80), which is the
  comparison the card declared. A filter must beat both its trigger and its complement; this one
  beats the trigger and loses to the complement in most years.
- The kept dates are concentrated in 2018-2019 (72 of 100 dates), so the edge rests on a narrow
  slice of the train years, with only 3 dates in 2017 and 13 in 2020.
- Directional move after costs is negative for the filter, its complement, G5 and the trigger
  alike: the week-bullish hit-rate edges here do not cover costs.
- No parameter was tuned after seeing these results, and none is proposed here as if pre-declared.
  A different threshold, state count or return window would be a new card and a new trial.

## Go-live

Not eligible, and no roster or `config/live_source.json` change follows from this result. No
validation query or test look is spent on this card.

## What to try next

- Nothing on this line from this card. The two replays are recorded as trials, win or lose, and
  the regime-filter question for A05B is answered on train in favour of the simpler rule already
  tested, subject to that rule's own weak unseen reading.

## Do order blocks help?

Not tested here. Running answer unchanged.
