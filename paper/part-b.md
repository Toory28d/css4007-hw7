# Part B — Paper calculation guide
Student: Essaulov Denis. Discount γ=1, α=0.1, all initial values zero. END has value 0.

## 1. Model-based
P(t|s,a)=N(s,a,t)/N(s,a); mean reward = sum of rewards / N(s,a,t).

| State/action | Successor | Count | Pair count | P | Mean R |
|---|---|---:|---:|---:|---:|
| A hit | B | 2 | 3 | 2/3 | 0 |
| A hit | END | 1 | 3 | 1/3 | -1 |
| B stick | END | 2 | 2 | 1 | (1-1)/2=0 |
| C hit | D | 1 | 1 | 1 | 0 |
| D hit | E | 1 | 1 | 1 | 0 |
| E stick | END | 1 | 1 | 1 | 0 |

All opposite action pairs are unobserved. Fixed-policy synchronous evaluation: V(k+1)(s)=Σ P(t|s,π(s))[R(s,π(s),t)+V(k)(t)].

Sweep 1: A=(2/3)(0+0)+(1/3)(-1+0)=-1/3; B=1(0+0)=0; C=1(0+0)=0; D=1(0+0)=0; E=1(0+0)=0.
Sweep 2 uses V1 only: A=(2/3)(0+V1(B))+(1/3)(-1+0)=-1/3; B=0; C=V1(D)=0; D=V1(E)=0; E=0.

| State | V0 | V1 | V2 |
|---|---:|---:|---:|
| A | 0 | -1/3 | -1/3 |
| B | 0 | 0 | 0 |
| C | 0 | 0 | 0 |
| D | 0 | 0 | 0 |
| E | 0 | 0 | 0 |

The empirical frequencies reflect only four constructed episodes; they are not true Blackjack probabilities.

## 2. Every-visit Monte Carlo
G=Σ future rewards, V(s)=ΣG/N(s).
Game 1: B=1, A=0+1=1. Game 2: A=-1. Game 3: E=0, D=0+0=0, C=0+0+0=0. Game 4: B=-1, A=0-1=-1.

| State | Returns | N | V |
|---|---|---:|---:|
| A | 1,-1,-1 | 3 | -1/3 |
| B | 1,-1 | 2 | 0 |
| C | 0 | 1 | 0 |
| D | 0 | 1 | 0 |
| E | 0 | 1 | 0 |

## 3. TD(0)
Target=r+V(t); new=old+0.1(target-old). Read successor before updating. For example pass 1 game 4 step 1: -0.1+0.1(0.1-(-0.1))=-0.08. Every row below substitutes old, r and successor into this same formula; the arithmetic is shown explicitly.

| Pass | Game.step | State | Old | r | V(t) | Target | Substitution and new |
|---|---|---|---:|---:|---:|---:|---|
|1|1.1|A|0|0|0|0|0+.1(0-0)=0|
|1|1.2|B|0|1|0|1|0+.1(1-0)=.1|
|1|2.1|A|0|-1|0|-1|0+.1(-1-0)=-.1|
|1|3.1|C|0|0|0|0|0+.1(0-0)=0|
|1|3.2|D|0|0|0|0|0+.1(0-0)=0|
|1|3.3|E|0|0|0|0|0+.1(0-0)=0|
|1|4.1|A|-.1|0|.1|.1|-.1+.1(.1+.1)=-.08|
|1|4.2|B|.1|-1|0|-1|.1+.1(-1-.1)=-.01|
|2|1.1|A|-.08|0|-.01|-.01|-.08+.1(-.01+.08)=-.073|
|2|1.2|B|-.01|1|0|1|-.01+.1(1+.01)=.091|
|2|2.1|A|-.073|-1|0|-1|-.073+.1(-1+.073)=-.1657|
|2|3.1|C|0|0|0|0|0+.1(0-0)=0|
|2|3.2|D|0|0|0|0|0+.1(0-0)=0|
|2|3.3|E|0|0|0|0|0+.1(0-0)=0|
|2|4.1|A|-.1657|0|.091|.091|-.1657+.1(.091+.1657)=-.14003|
|2|4.2|B|.091|-1|0|-1|.091+.1(-1-.091)=-.0181|

|State|After pass 1|After pass 2|
|---|---:|---:|
|A|-.08|-.14003|
|B|-.01|-.0181|
|C|0|0|
|D|0|0|
|E|0|0|

## 4. Q-learning
Target=r+max(Q(t,stick),Q(t,hit)); new=old+0.1(target-old). Both actions count even if unobserved. END max=0.

| Pass | Game.step | State/action | Old | r | max next | Target | Substitution and new |
|---|---|---|---:|---:|---:|---:|---|
|1|1.1|A hit|0|0|0|0|0+.1(0-0)=0|
|1|1.2|B stick|0|1|0|1|0+.1(1-0)=.1|
|1|2.1|A hit|0|-1|0|-1|0+.1(-1-0)=-.1|
|1|3.1|C hit|0|0|0|0|0+.1(0-0)=0|
|1|3.2|D hit|0|0|0|0|0+.1(0-0)=0|
|1|3.3|E stick|0|0|0|0|0+.1(0-0)=0|
|1|4.1|A hit|-.1|0|.1|.1|-.1+.1(.1+.1)=-.08|
|1|4.2|B stick|.1|-1|0|-1|.1+.1(-1-.1)=-.01|
|2|1.1|A hit|-.08|0|0|0|-.08+.1(0+.08)=-.072|
|2|1.2|B stick|-.01|1|0|1|-.01+.1(1+.01)=.091|
|2|2.1|A hit|-.072|-1|0|-1|-.072+.1(-1+.072)=-.1648|
|2|3.1|C hit|0|0|0|0|0+.1(0-0)=0|
|2|3.2|D hit|0|0|0|0|0+.1(0-0)=0|
|2|3.3|E stick|0|0|0|0|0+.1(0-0)=0|
|2|4.1|A hit|-.1648|0|.091|.091|-.1648+.1(.091+.1648)=-.13922|
|2|4.2|B stick|.091|-1|0|-1|.091+.1(-1-.091)=-.0181|

|State|Pass 1 stick|Pass 1 hit|Pass 2 stick|Pass 2 hit|Final greedy|
|---|---:|---:|---:|---:|---|
|A|0|-.08|0|-.13922|stick (untried)|
|B|-.01|0|-.0181|0|hit (untried)|
|C|0|0|0|0|tie|
|D|0|0|0|0|tie|
|E|0|0|0|0|tie|

Pass 2 game 1 step 1 differs from TD because max(-.01,0)=0, not -.01. Zero for an untried action is initialization, not evidence of quality. Model evaluation uses empirical transition averages; MC averages complete returns; TD bootstraps online with constant α; Q bootstraps off-policy using max. They differ because of limited samples and update rules. Prescribed replay does not test exploration or action selection.
