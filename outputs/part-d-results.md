# Part D — Simulation results

Full configured experiment.

## Frozen evaluation

| Training seed | Policy | Evaluation seed | Wins | Losses | Draws | Cut-offs | Mean reward |
|---|---|---|---|---|---|---|---|
| 11 | baseline | 1011 | 2962 | 6462 | 576 | 0 | -0.35 |
| 11 | Q eps=0.2 | 1011 | 4204 | 4894 | 902 | 0 | -0.069 |
| 11 | Q eps=0 | 1011 | 4102 | 4900 | 998 | 0 | -0.0798 |
| 22 | baseline | 1022 | 2935 | 6481 | 584 | 0 | -0.3546 |
| 22 | Q eps=0.2 | 1022 | 4209 | 4847 | 944 | 0 | -0.0638 |
| 22 | Q eps=0 | 1022 | 4161 | 4909 | 930 | 0 | -0.0748 |
| 33 | baseline | 1033 | 2950 | 6496 | 554 | 0 | -0.3546 |
| 33 | Q eps=0.2 | 1033 | 4178 | 4941 | 881 | 0 | -0.0763 |
| 33 | Q eps=0 | 1033 | 4227 | 4877 | 896 | 0 | -0.065 |

All means exclude cut-offs; each completed game contributes +1, -1 or 0.

- baseline: average of 3 available seed means = -0.353067.
- Q eps=0.2: average of 3 available seed means = -0.069700.
- Q eps=0: average of 3 available seed means = -0.073200.
- Seed 11 Q eps=0.2 vs baseline: +0.281000 (improved).
- Seed 11 Q eps=0 vs baseline: +0.270200 (improved).
- Seed 22 Q eps=0.2 vs baseline: +0.290800 (improved).
- Seed 22 Q eps=0 vs baseline: +0.279800 (improved).
- Seed 33 Q eps=0.2 vs baseline: +0.278300 (improved).
- Seed 33 Q eps=0 vs baseline: +0.289600 (improved).

## Fixed-policy convergence and coverage

|Seed|Games|Complete|Cut-offs|Observed states|Missing successor dependency|Sweeps|Converged|
|---|---|---|---|---|---|---|---|
| 11 | 100 | 100 | 0 | 96 | 0 | 6 | True |
| 11 | 1000 | 1000 | 0 | 243 | 0 | 12 | True |
| 11 | 10000 | 10000 | 0 | 280 | 0 | 11 | True |
| 22 | 100 | 100 | 0 | 116 | 0 | 6 | True |
| 22 | 1000 | 1000 | 0 | 245 | 0 | 10 | True |
| 22 | 10000 | 10000 | 0 | 280 | 0 | 11 | True |
| 33 | 100 | 100 | 0 | 118 | 0 | 5 | True |
| 33 | 1000 | 1000 | 0 | 247 | 0 | 11 | True |
| 33 | 10000 | 10000 | 0 | 280 | 0 | 11 | True |

## Frequently and rarely visited examples

Selected by final visit frequency, not by outcome. Blank = no estimate. A dependency flag means zero was used provisionally for an unknown model successor.

|Seed|Checkpoint|State|Final visits|Visits now|Model|MC|TD|Missing dependency|
|---|---|---|---|---|---|---|---|---|
| 11 | 100 | [4,6,0] | 1 | 0 |  |  |  | 0 |
| 11 | 100 | [4,9,0] | 1 | 0 |  |  |  | 0 |
| 11 | 100 | [12,4,1] | 1 | 0 |  |  |  | 0 |
| 11 | 100 | [18,10,0] | 415 | 6 | -0.17777777777777778 | 0.0 | -0.161459 | 0 |
| 11 | 100 | [19,10,0] | 447 | 7 | -0.2952380952380952 | -0.2857142857142857 | -0.279459 | 0 |
| 11 | 100 | [20,10,0] | 606 | 6 | 0.3333333333333333 | 0.3333333333333333 | 0.1729 | 0 |
| 11 | 1000 | [4,6,0] | 1 | 1 | -0.619925972465035 | -1.0 | 0.0 | 0 |
| 11 | 1000 | [4,9,0] | 1 | 1 | -0.6529983305274971 | 1.0 | 0.0 | 0 |
| 11 | 1000 | [12,4,1] | 1 | 0 |  |  |  | 0 |
| 11 | 1000 | [18,10,0] | 415 | 43 | -0.647229146504785 | -0.5813953488372093 | -0.8186907364798415 | 0 |
| 11 | 1000 | [19,10,0] | 447 | 61 | -0.6649852879361076 | -0.6885245901639344 | -0.7754312076014195 | 0 |
| 11 | 1000 | [20,10,0] | 606 | 60 | 0.4666666666666667 | 0.4666666666666667 | 0.5111009581111883 | 0 |
| 11 | 10000 | [4,6,0] | 1 | 1 | -0.6928299931129962 | -1.0 | 0.0 | 0 |
| 11 | 10000 | [4,9,0] | 1 | 1 | -0.48834399111265575 | 1.0 | 0.0 | 0 |
| 11 | 10000 | [12,4,1] | 1 | 1 | -0.6659898680682773 | -1.0 | -0.07446210444577427 | 0 |
| 11 | 10000 | [18,10,0] | 415 | 415 | -0.7588582398070697 | -0.7373493975903614 | -0.9427100298893586 | 0 |
| 11 | 10000 | [19,10,0] | 447 | 447 | -0.7285333452213626 | -0.7360178970917226 | -0.7230876053132103 | 0 |
| 11 | 10000 | [20,10,0] | 606 | 606 | 0.4158415841584158 | 0.4158415841584158 | 0.43929552797343135 | 0 |
| 22 | 100 | [4,2,0] | 2 | 0 |  |  |  | 0 |
| 22 | 100 | [4,7,0] | 2 | 0 |  |  |  | 0 |
| 22 | 100 | [12,3,1] | 2 | 1 | 0.0 | 0.0 | 0.0 | 0 |
| 22 | 100 | [18,10,0] | 444 | 4 | -1.0 | -1.0 | -0.34390000000000004 | 0 |
| 22 | 100 | [19,10,0] | 441 | 2 | -0.25 | -0.5 | -0.081 | 0 |
| 22 | 100 | [20,10,0] | 633 | 4 | 0.5 | 0.5 | 0.1729 | 0 |
| 22 | 1000 | [4,2,0] | 2 | 0 |  |  |  | 0 |
| 22 | 1000 | [4,7,0] | 2 | 0 |  |  |  | 0 |
| 22 | 1000 | [12,3,1] | 2 | 1 | 0.8 | 0.0 | 0.0 | 0 |
| 22 | 1000 | [18,10,0] | 444 | 43 | -0.76926720238412 | -0.7906976744186046 | -0.8362019607772198 | 0 |
| 22 | 1000 | [19,10,0] | 441 | 46 | -0.825858123569794 | -0.8043478260869565 | -0.9286027379478339 | 0 |
| 22 | 1000 | [20,10,0] | 633 | 65 | 0.4 | 0.4 | 0.2852321207521159 | 0 |
| 22 | 10000 | [4,2,0] | 2 | 2 | -0.5218107882111992 | -1.0 | -0.08158422954467229 | 0 |
| 22 | 10000 | [4,7,0] | 2 | 2 | -0.6173414504858974 | 0.0 | -0.09794537525331251 | 0 |
| 22 | 10000 | [12,3,1] | 2 | 2 | 0.17991229891339167 | -0.5 | -0.02579394519734839 | 0 |
| 22 | 10000 | [18,10,0] | 444 | 444 | -0.7192519342088599 | -0.7162162162162162 | -0.7817411732685576 | 0 |
| 22 | 10000 | [19,10,0] | 441 | 441 | -0.7742293141634771 | -0.780045351473923 | -0.8322545800462924 | 0 |
| 22 | 10000 | [20,10,0] | 633 | 633 | 0.41706161137440756 | 0.41706161137440756 | 0.09364138399223257 | 0 |
| 33 | 100 | [4,4,0] | 3 | 0 |  |  |  | 0 |
| 33 | 100 | [4,6,0] | 3 | 0 |  |  |  | 0 |
| 33 | 100 | [5,3,0] | 2 | 0 |  |  |  | 0 |
| 33 | 100 | [16,10,0] | 447 | 5 | -0.64 | -0.6 | -0.34390000000000004 | 0 |
| 33 | 100 | [19,10,0] | 496 | 4 | -0.55 | -0.5 | -0.2268 | 0 |
| 33 | 100 | [20,10,0] | 616 | 5 | 0.8 | 0.8 | 0.32851 | 0 |
| 33 | 1000 | [4,4,0] | 3 | 1 | -0.4952133961366916 | -1.0 | -0.0017509655800000007 | 0 |
| 33 | 1000 | [4,6,0] | 3 | 1 | -0.6334518398268398 | -1.0 | -0.000791 | 0 |
| 33 | 1000 | [5,3,0] | 2 | 0 |  |  |  | 0 |
| 33 | 1000 | [16,10,0] | 447 | 37 | -0.6836049885029477 | -0.7297297297297297 | -0.6228108230948723 | 0 |
| 33 | 1000 | [19,10,0] | 496 | 49 | -0.6762258150013252 | -0.6530612244897959 | -0.6877451860851964 | 0 |
| 33 | 1000 | [20,10,0] | 616 | 70 | 0.37142857142857144 | 0.37142857142857144 | 0.518775483751841 | 0 |
| 33 | 10000 | [4,4,0] | 3 | 3 | -0.354502945205124 | -1.0 | -0.07812870419149232 | 0 |
| 33 | 10000 | [4,6,0] | 3 | 3 | -0.4607999779229434 | -0.3333333333333333 | -0.0887971042900562 | 0 |
| 33 | 10000 | [5,3,0] | 2 | 2 | -0.6725118287457366 | -1.0 | -0.11936468021293259 | 0 |
| 33 | 10000 | [16,10,0] | 447 | 447 | -0.7453568324946162 | -0.7427293064876958 | -0.43412770204152507 | 0 |
| 33 | 10000 | [19,10,0] | 496 | 496 | -0.7477616699473748 | -0.7379032258064516 | -0.7857580591009701 | 0 |
| 33 | 10000 | [20,10,0] | 616 | 616 | 0.45454545454545453 | 0.45454545454545453 | 0.4925601112242385 | 0 |

## Changes across checkpoints

- Seed 11, [4,6,0]: visits 0 → 1; model acquired estimate -0.6928; MC acquired estimate -1.0000; TD acquired estimate 0.0000.
- Seed 11, [4,9,0]: visits 0 → 1; model acquired estimate -0.4883; MC acquired estimate 1.0000; TD acquired estimate 0.0000.
- Seed 11, [12,4,1]: visits 0 → 1; model acquired estimate -0.6660; MC acquired estimate -1.0000; TD acquired estimate -0.0745.
- Seed 11, [18,10,0]: visits 6 → 415; model -0.1778 → -0.7589; MC 0.0000 → -0.7373; TD -0.1615 → -0.9427.
- Seed 11, [19,10,0]: visits 7 → 447; model -0.2952 → -0.7285; MC -0.2857 → -0.7360; TD -0.2795 → -0.7231.
- Seed 11, [20,10,0]: visits 6 → 606; model 0.3333 → 0.4158; MC 0.3333 → 0.4158; TD 0.1729 → 0.4393.
- Seed 22, [4,2,0]: visits 0 → 2; model acquired estimate -0.5218; MC acquired estimate -1.0000; TD acquired estimate -0.0816.
- Seed 22, [4,7,0]: visits 0 → 2; model acquired estimate -0.6173; MC acquired estimate 0.0000; TD acquired estimate -0.0979.
- Seed 22, [12,3,1]: visits 1 → 2; model 0.0000 → 0.1799; MC 0.0000 → -0.5000; TD 0.0000 → -0.0258.
- Seed 22, [18,10,0]: visits 4 → 444; model -1.0000 → -0.7193; MC -1.0000 → -0.7162; TD -0.3439 → -0.7817.
- Seed 22, [19,10,0]: visits 2 → 441; model -0.2500 → -0.7742; MC -0.5000 → -0.7800; TD -0.0810 → -0.8323.
- Seed 22, [20,10,0]: visits 4 → 633; model 0.5000 → 0.4171; MC 0.5000 → 0.4171; TD 0.1729 → 0.0936.
- Seed 33, [4,4,0]: visits 0 → 3; model acquired estimate -0.3545; MC acquired estimate -1.0000; TD acquired estimate -0.0781.
- Seed 33, [4,6,0]: visits 0 → 3; model acquired estimate -0.4608; MC acquired estimate -0.3333; TD acquired estimate -0.0888.
- Seed 33, [5,3,0]: visits 0 → 2; model acquired estimate -0.6725; MC acquired estimate -1.0000; TD acquired estimate -0.1194.
- Seed 33, [16,10,0]: visits 5 → 447; model -0.6400 → -0.7454; MC -0.6000 → -0.7427; TD -0.3439 → -0.4341.
- Seed 33, [19,10,0]: visits 4 → 496; model -0.5500 → -0.7478; MC -0.5000 → -0.7379; TD -0.2268 → -0.7858.
- Seed 33, [20,10,0]: visits 5 → 616; model 0.8000 → 0.4545; MC 0.8000 → 0.4545; TD 0.3285 → 0.4926.

## Interpretation
Model-based learning estimates transition frequencies and mean rewards, then solves the empirical fixed-policy Bellman equations. MC averages observed full returns; TD uses observed one-step rewards and bootstraps with constant learning rate. MC and model can agree when complete trajectories cover the same empirical transitions, while TD remains sensitive to ordering and recent samples. More visits generally reduce sampling uncertainty, but do not guarantee monotonic improvement. Rare states and unobserved actions have poor coverage. Q-learning learns action values; its greedy policy may differ from the fixed policy. Epsilon 0 still has random greedy ties, and can get stuck with poorly explored actions. Initial zeros are not observed estimates (see action counts). An ace permits some hits without busting because its value can fall from 11 to 1. Terminal targets contain only reward. No learner reads hidden cards.

Training curves are from exploratory training, not frozen evaluation. Paired environment seeds do not guarantee identical card trajectories when policies choose different actions. All seeds are shown above; finite experience and constant alpha do not guarantee an improvement.

Cut-offs, if any, are listed in JSON files. Fixed-policy incomplete games are excluded from all three estimates; Q uses observed transitions before the cap without treating it as terminal. Cut-offs are excluded from win/loss/draw and mean reward. Investigate any listed game using its seed and game index.
