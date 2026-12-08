# Part A — States and actions (handwriting guide)
Student: Essaulov Denis

Blackjack: a state observation is (player sum, dealer showing, usable ace). Hit (1) draws a card, stick (0) ends the player's turn and triggers dealer play. A nonterminal hit yields 0; a win/loss/draw yields +1/-1/0. A bust or resolved dealer game is terminal. An ace can change from 11 to 1, so equal totals with different usable-ace flags have different transition distributions. For example hard 17 + 10 busts, whereas soft 17 + 10 becomes hard 17.

## Blackjack
- Restricted observation table: 10 × 10 × 2 = 200 entries (exact encoding count). Two action labels, both legal at a decision; Q entries = 200 × 2 = 400.
- Below-12 observations and END are omitted; hidden cards and underlying hands are not included. Full simulator state stores both hands, phase, and random draw mechanism. Observation (18,6,no) can be player 10+8 or 9+9, dealer showing 6 with different hidden cards. Exposing the hidden card would violate the information available to the player.

## Durak
- C(36,6) = 36!/(6!30!) = 1,947,792 unordered six-card hands. The order of cards in a hand does not matter. This counts only one component of the state.
- Known own six cards and exposed trump outside the hand leave 36-6-1=29 unknown cards. C(29,6) = 29!/(6!23!) = 475,020 possible opponent hands. Stock order remains unknown, and affects future draws.
- Opening: six distinct legal card plays. Global elementary action labels can be 36 card identities plus pick-up and end attack (38 labels), not all legal at a given turn.
- Defense against 10♣ with hearts trump: A♣, 7♥, Q♥ and pick-up = 4 legal actions. 6♣ and 9♣ are too low; 8♠ is wrong suit.
- Full state: both hands, attack/defense pairs, trump suit/card, ordered stock, discarded cards, attack/defense phase, current player and any turn/attack-limit information. Observation: own hand, visible table, exposed trump, stock size, public discards/history, opponent hand size, phase and turn, not hidden hand or stock order. Identical visible tables can conceal different opponent hands and future outcomes.

## Tic-tac-toe
- 3^9 = 19,683 board encodings (upper bound on reachable legal boards). Some have impossible X/O counts, and others require continuing after a win. Full board and side to move/terminal status suffice; no hidden information. For legal nonterminal boards, equal counts mean X moves, one extra X means O moves. Multiplying by two counts inconsistent turns as well.
- Nine coordinate action labels. Given X O X / . O . / . . ., counts X=2, O=2, so X moves. Legal placements (row,column): (2,1),(2,3),(3,1),(3,2),(3,3): five.

## Nim
- Labeled pile configurations: (2+1)(3+1)(4+1)=60 exact encodings within limits. Including player label gives 60×2=120 encodings, an upper bound, not necessarily reachable for a fixed starter. Full information; empty piles terminal.
- (2,3,4): (1,1),(1,2),(2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(3,4): nine legal actions, also nine global labels under these limits.
- (0,1,2): (2,1),(3,1),(3,2): three. (0,0,0): zero.
- A pile choice alone does not specify the removed amount. With unlabeled piles, permutations representing identical multisets merge; limits and counting must be reconsidered.

| Game | Representation | Formula | Type | Action | Legal example | Hidden information |
|---|---|---|---|---|---|---|
| Blackjack | restricted observation | 10×10×2=200 | exact entries | hit/stick | 2 | dealer hidden card |
| Durak | one hand / candidate opponent | C(36,6), C(29,6) | components only | card / pickup / end | 6 opening; 4 defense | opponent hand, stock order |
| Tic-tac-toe | board | 3^9=19683 | upper bound | square | 5 | none |
| Nim | labeled piles and player | 3×4×5×2=120 | encoding upper bound | pile and quantity | 9 / 3 / 0 | none |

Durak has especially large tables because of combinatorial hands, stock, table and turn information. Tic-tac-toe has more naive board encodings than restricted Blackjack or Nim. Global action labels are possible across all positions; legal actions depend on current position.
