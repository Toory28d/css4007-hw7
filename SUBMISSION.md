# HW7 submission — Blackjack
Student: Essaulov Denis
Course: CSS-4007 Artificial Intelligence

## AI-use declaration
ChatGPT assisted with the counting answers, worked calculation guide, algorithm implementations, independent numerical comparison, experiment runner and documentation. The student ran the full Gymnasium experiment locally and supplied the resulting output archive and terminal screenshot. ChatGPT checked the output files and incorporated their actual results into this report. Genuine handwritten work and its original commit history have not been provided for verification. No paper photos, commit history or simulated-game results have been fabricated.

## Setup and reproduction
The full experiment ran successfully on Python 3.14.6 (Windows). Install dependencies with `python -m pip install -r requirements.txt` (or `uv pip install -r requirements.txt` in an activated uv environment). Versions are pinned in requirements.txt; actual simulation versions will be recorded in `outputs/versions.json`.

- `python replay.py` — supplied histories, exact paper replay.
- `python -m unittest -v test_learners` — deterministic unit tests, not Gymnasium experiments.
- `python experiment.py --smoke` — optional small integration run (separate outputs, not submission data).
- `python experiment.py` — fixed-policy games, training and frozen-policy evaluation (all required seeds and sizes).

Replay and unit tests were originally executed in the preparation environment with Python 3.13.5 and NumPy 2.3.5. The student subsequently executed the full Part D experiment locally. Actual versions from [versions.json](outputs/versions.json): Python 3.14.6, Gymnasium 1.2.3, NumPy 2.3.5 and Matplotlib 3.10.8. The smoke flag was false. The uploaded archive contains the full results.

## Part A — Count states and actions
[Worked answers and comparison table](paper/part-a.md). Handwrite the answers and save your own scans/photos under `paper/`.

## Part B — Paper calculations
[Worked calculation guide](paper/part-b.md). The guide is not a scan of original handwritten work. Actual scans/photos and the required chronological Git commits are not included in this archive. Add the genuine paper work and retain corrections separately. Do not misrepresent the chronology; consult the professor if the paper-first requirement was not met.

## Part C — Reproduce the calculations
[Replay output](outputs/paper-replay/replay.txt) and [paper/program comparison](outputs/paper-replay/comparison.csv). All 210 comparisons match within 1e-12. Tiny floating-point differences arise from binary floating-point arithmetic. The program uses the exact starter CSV histories and two synchronous model sweeps, one every-visit MC pass, and two TD and Q passes. All original manual-reference values are preserved in the calculation guide and replay source.

| Method | State/action | Stage | Paper | Program (rounded) | Difference (rounded) |
|---|---|---|---:|---:|---:|
| Model | A | sweep 2 | -1/3 | -0.333333333333 | 0 |
| MC | A | pass 1 | -1/3 | -0.333333333333 | 0 |
| TD | A | pass 2 | -0.14003 | -0.14003 | 0 |
| TD | B | pass 2 | -0.0181 | -0.0181 | 0 |
| Q | A/hit | pass 2 | -0.13922 | -0.13922 | 0 |
| Q | B/stick | pass 2 | -0.0181 | -0.0181 | 0 |

## Part D — Simulated games
**Completed locally in Gymnasium.** The [generated numerical report](outputs/part-d-results.md) includes all seed results, fixed-policy coverage/convergence, high/low visit comparisons and checkpoint changes. The supplied archive was checked: 30,000 fixed-policy games, 300,000 training games and 90,000 evaluation games, for 420,000 total. No cut-offs occurred. All nine model evaluations converged, and all 210 paper-replay comparisons match within 1e-12 (maximum absolute difference 2.78e-17).

### Fixed-policy value estimates
The same saved CSV games are read back and fed in identical order to all three learners. The model stores counts and mean rewards and applies synchronous Bellman expectation updates (tolerance 1e-6, cap 10000 sweeps). Unknown successor estimates are provisionally zero and flagged transitively; unvisited state values are blank and unobserved pairs are explicitly marked. Every-visit MC averages complete returns. TD uses immediate updates with alpha 0.1 and gamma 1. Visit counts and grids for each ace flag are in `outputs/fixed/<seed>/<checkpoint>/`. No exact true-value reference is assumed. The report selects three least and three most visited observed states per seed, comparing all checkpoints. Rare states can vary sharply, and constant-alpha TD can fluctuate even with more data.


| Seed | Observed states at 100 | At 1,000 | At 10,000 | Sweeps (100 / 1,000 / 10,000) |
| --- | ---: | ---: | ---: | --- |
| 11 | 96 | 243 | 280 | 6 / 12 / 11 |
| 22 | 116 | 245 | 280 | 6 / 10 / 11 |
| 33 | 118 | 247 | 280 | 5 / 11 / 11 |

All nine runs converged and none of their estimated states had missing successor dependencies. The output grids have 360 encodings (sums 4–21, 10 dealer cards and two ace flags); 80 impossible combinations with usable ace and sum below 12 remain unobserved. The fixed policy does not sample the alternative action at a visited state. A blank value is not an estimate of zero.

For seed 11, state (18,10,0) increased from 6 to 415 visits: model -0.1778 to -0.7589, MC 0 to -0.7373, and TD -0.1615 to -0.9427. State (20,10,0) increased from 6 to 606 visits: final model and MC both 0.4158 and TD 0.4393. In seed 22, the same state had 633 visits, model/MC 0.4171 but TD only 0.0936, illustrating constant-alpha sensitivity to recent results. For seed 11, (4,9,0) was visited only once: model -0.4883, MC +1 and TD 0. The single observed return is not a reliable estimate of its expected value. See the generated report for all eighteen selected states at all three checkpoints.

### Q-learning and baseline evaluation
Fresh Q tables are trained with epsilon 0.2 and 0 for 50000 games each, with independently seeded action RNGs and uniform random greedy tie-breaking. Frozen policies are evaluated on 10000 games with paired seeds 1011, 1022, 1033. Evaluation does not update the tables and has no exploration branch. The baseline is evaluated once per paired seed. See generated `outputs/evaluation.csv` and `outputs/part-d-results.md` for all actual results, including failures. Q initialization zeros are not evidence for unobserved actions. Counts and tie labels distinguish those cases.


| Training seed | Policy | Evaluation seed | Wins | Losses | Draws | Cut-offs | Mean reward |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 11 | baseline | 1011 | 2962 | 6462 | 576 | 0 | -0.3500 |
| 11 | Q eps=0.2 | 1011 | 4204 | 4894 | 902 | 0 | -0.0690 |
| 11 | Q eps=0 | 1011 | 4102 | 4900 | 998 | 0 | -0.0798 |
| 22 | baseline | 1022 | 2935 | 6481 | 584 | 0 | -0.3546 |
| 22 | Q eps=0.2 | 1022 | 4209 | 4847 | 944 | 0 | -0.0638 |
| 22 | Q eps=0 | 1022 | 4161 | 4909 | 930 | 0 | -0.0748 |
| 33 | baseline | 1033 | 2950 | 6496 | 554 | 0 | -0.3546 |
| 33 | Q eps=0.2 | 1033 | 4178 | 4941 | 881 | 0 | -0.0763 |
| 33 | Q eps=0 | 1033 | 4227 | 4877 | 896 | 0 | -0.0650 |

| Policy | Total wins | Total losses | Total draws | Win rate | Mean reward (3 seeds) |
| --- | ---: | ---: | ---: | ---: | ---: |
| baseline | 8847 | 19439 | 1714 | 29.49% | -0.353067 |
| Q eps=0.2 | 12591 | 14682 | 2727 | 41.97% | -0.069700 |
| Q eps=0 | 12490 | 14686 | 2824 | 41.63% | -0.073200 |

Both learned policies improved on the baseline in all three seeds. Mean reward improved by 0.283367 with epsilon 0.2 and 0.279867 with epsilon 0. The exploratory policy performed better on seeds 11 and 22, while epsilon 0 performed better on seed 33. The mean advantage of exploration is only 0.0035; these three runs do not establish a universal superiority. All mean rewards remain negative.

### Exploration and training coverage

| Seed | Epsilon | Observed states | States with both actions visited | First block reward | Last block reward | Overall training mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 11 | 0.2 | 280 | 279 | -0.162 | -0.120 | -0.14640 |
| 11 | 0 | 280 | 264 | -0.216 | -0.061 | -0.08424 |
| 22 | 0.2 | 280 | 280 | -0.234 | -0.147 | -0.15190 |
| 22 | 0 | 280 | 259 | -0.168 | -0.107 | -0.08014 |
| 33 | 0.2 | 280 | 280 | -0.232 | -0.138 | -0.14708 |
| 33 | 0 | 280 | 259 | -0.116 | -0.064 | -0.07548 |

Epsilon 0.2 sampled both actions in 279–280 of the 280 observed states, compared with 259–264 for epsilon 0. Random greedy ties allow some exploration even with epsilon 0. Exploratory training has lower average reward than greedy training here because random actions can be suboptimal; frozen evaluation removes exploration and is the appropriate comparison. Each run has 50 blocks of 1,000 games, and the curves fluctuate rather than improve monotonically.

### Plots and learned policies
Training means in blocks of 1000 games appear in `outputs/q/eps*/<seed>/training_blocks.csv` and `outputs/training_curves.png`. They are separate from frozen-policy evaluation. Ace-separated Q values, counts and policies are stored alongside the long-form Q table.

### Explain your results
Model-based learning learns an empirical environment model and evaluates the fixed policy. MC learns state values from completed returns, TD learns state values from one-step targets, and Q-learning learns action values with a max target and selects actions. END is not a decision state and contributes zero continuation. Soft hands can absorb some otherwise busting cards, so usable-ace information changes the transition distribution. Exploration broadens action coverage; epsilon zero still randomly breaks ties but may underexplore. Different policies can consume random cards differently even with paired seeds. Finite training does not guarantee an advantage over the baseline: the generated report compares every seed rather than claiming a hypothetical improvement.

All runs enforce 100 player actions. Fixed-policy incomplete games are excluded from all three learners, so they still share identical complete trajectories. Q uses observed pre-cutoff transitions with nonterminal bootstrap; cutoffs are not terminal rewards. Cut-off game indices are recorded and excluded from win/loss/draw counts and mean rewards. Investigate any nonempty cutoff lists with the corresponding seed before submitting.

## Verification and remaining submission items

The received archive passed ZIP integrity checks. Fixed-policy logs contain 10,000 distinct completed games for each seed, with at most seven player actions per game, and match the prescribed policy and END encoding. All six training summaries contain 50 blocks of 1,000 games. All nine evaluation counts total 10,000 and their mean rewards equal (wins - losses) / 10,000. The actual simulation was run by the student, not independently rerun here. Paper scans, public fork status and required paper-before-code commit chronology remain unverified.
