# Spider Solitaire — verified winning roadmap

**176 actions: 171 legal moves + 5 stock deals. All 104 cards removed, eight complete suits, no undo.**

Use this roadmap only for the mapped fixed deal. C1–C10 are numbered left to right. Move the entire listed sequence together; all sequences are descending and same-suit. The target is the exposed card in the destination immediately before the move. Press L only on the five indicated steps. If a card or reveal differs, stop rather than improvising. A♣ at the deepest position of C1 was inferred from the complete inventory.

The search found a winning path; it is not claimed to be the shortest possible. An independent Python replay validated every transfer, stock deal, reveal, completed suit and the 104-card inventory after every action.

## Starting deal (hidden cards in reveal order)

| Column | Initially exposed | Hidden cards, next to deepest |
|---|---|---|
| C1 | 8♦ | K♥ K♣ 8♠ 5♦ A♣ |
| C2 | 2♣ | 8♠ 10♥ 6♠ 10♠ 5♥ |
| C3 | 6♦ | 6♥ 4♠ 2♦ A♥ 7♣ |
| C4 | 5♣ | K♥ A♣ 3♠ 10♠ A♦ |
| C5 | Q♣ | K♣ 5♠ Q♦ 9♥ |
| C6 | 4♠ | 2♦ 3♣ 3♥ A♥ |
| C7 | 2♥ | 9♣ K♦ 9♦ 9♠ |
| C8 | 7♠ | 7♠ Q♦ A♠ 7♦ |
| C9 | K♦ | 4♣ 7♦ 3♥ 6♣ |
| C10 | 7♣ | 2♣ 4♦ 10♦ 4♣ |

## Stock cards (C1 to C10)

| Round | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 | C10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | J♣ | 4♥ | 3♣ | 3♠ | Q♠ | J♠ | 8♥ | 2♥ | 5♠ | 10♣ |
| 2 | 8♣ | 9♥ | 3♦ | 5♦ | 10♦ | 9♠ | 2♠ | J♣ | 4♥ | Q♥ |
| 3 | J♦ | J♠ | 6♣ | 8♦ | Q♠ | 5♥ | 4♦ | 9♦ | 8♥ | Q♣ |
| 4 | K♠ | Q♥ | J♥ | 6♥ | J♦ | A♠ | 9♣ | J♥ | 10♥ | 7♥ |
| 5 | 6♠ | 3♦ | 7♥ | K♠ | 5♣ | 10♣ | 8♣ | 6♦ | A♦ | 2♠ |

## Roadmap

### Phase 1 — Before the first deal

| Step | From | Move | To | Target | Expected reveal / result |
|---:|---|---|---|---|---|
| 1 | C5 | Q♣ | C9 | K♦ | C5 reveals K♣ |
| 2 | C9 | Q♣ | C5 | K♣ | — |
| 3 | C10 | 7♣ | C1 | 8♦ | C10 reveals 2♣ |
| 4 | C3 | 6♦ | C1 | 7♣ | C3 reveals 6♥ |
| 5 | C3 | 6♥ | C8 | 7♠ | C3 reveals 4♠ |
| 6 | C4 | 5♣ | C8 | 6♥ | C4 reveals K♥ |
| 7 | C3 | 4♠ | C8 | 5♣ | C3 reveals 2♦ |
| 8 | — | Press L | — | — | Stock round 1; 4 left |

**Checkpoint after step 8:** C1: J♣ · C2: 4♥ · C3: 3♣ · C4: 3♠ · C5: Q♠ · C6: J♠ · C7: 8♥ · C8: 2♥ · C9: 5♠ · C10: 10♣. Completed suits: 0/8.


### Phase 2 — After stock round 1

| Step | From | Move | To | Target | Expected reveal / result |
|---:|---|---|---|---|---|
| 9 | C10 | 10♣ | C1 | J♣ | — |
| 10 | C6 | J♠ | C5 | Q♠ | — |
| 11 | C6 | 4♠ | C9 | 5♠ | C6 reveals 2♦ |
| 12 | C10 | 2♣ | C3 | 3♣ | C10 reveals 4♦ |
| 13 | C6 | 2♦ | C4 | 3♠ | C6 reveals 3♣ |
| 14 | C6 | 3♣ | C10 | 4♦ | C6 reveals 3♥ |
| 15 | C6 | 3♥ | C2 | 4♥ | C6 reveals A♥ |
| 16 | C6 | A♥ | C8 | 2♥ | — |
| 17 | C8 | 2♥ A♥ | C2 | 3♥ | — |
| 18 | C3 | 3♣ 2♣ | C8 | 4♠ | — |
| 19 | C3 | 2♦ | C10 | 3♣ | C3 reveals A♥ |
| 20 | C3 | A♥ | C10 | 2♦ | C3 reveals 7♣ |
| 21 | C3 | 7♣ | C7 | 8♥ | — |
| 22 | C5 | Q♠ J♠ | C6 | Empty | — |
| 23 | C1 | J♣ 10♣ | C5 | Q♣ | — |
| 24 | C9 | 5♠ 4♠ | C1 | 6♦ | — |
| 25 | C6 | Q♠ J♠ | C9 | K♦ | — |
| 26 | C4 | 2♦ | C6 | Empty | — |
| 27 | C4 | 3♠ | C1 | 4♠ | — |
| 28 | C6 | 2♦ | C1 | 3♠ | — |
| 29 | C4 | K♥ | C6 | Empty | C4 reveals A♣ |
| 30 | C9 | Q♠ J♠ | C6 | K♥ | — |
| 31 | C4 | A♣ | C8 | 2♣ | C4 reveals 3♠ |
| 32 | C9 | K♦ | C3 | Empty | C9 reveals 4♣ |
| 33 | C8 | 3♣ 2♣ A♣ | C9 | 4♣ | — |
| 34 | C4 | 3♠ | C8 | 4♠ | C4 reveals 10♠ |
| 35 | C4 | 10♠ | C6 | J♠ | C4 reveals A♦ |
| 36 | C4 | A♦ | C1 | 2♦ | — |
| 37 | C5 | K♣ Q♣ J♣ 10♣ | C4 | Empty | C5 reveals 5♠ |
| 38 | C8 | 4♠ 3♠ | C5 | 5♠ | — |
| 39 | C9 | 4♣ 3♣ 2♣ A♣ | C8 | 5♣ | C9 reveals 7♦ |
| 40 | — | Press L | — | — | Stock round 2; 3 left |

**Checkpoint after step 40:** C1: 8♣ · C2: 9♥ · C3: 3♦ · C4: 5♦ · C5: 10♦ · C6: 9♠ · C7: 2♠ · C8: J♣ · C9: 4♥ · C10: Q♥. Completed suits: 0/8.


### Phase 3 — After stock round 2

| Step | From | Move | To | Target | Expected reveal / result |
|---:|---|---|---|---|---|
| 41 | C7 | 2♠ | C3 | 3♦ | — |
| 42 | C7 | 7♣ | C1 | 8♣ | — |
| 43 | C7 | 8♥ | C2 | 9♥ | — |
| 44 | C9 | 4♥ | C4 | 5♦ | — |
| 45 | C9 | 7♦ | C2 | 8♥ | C9 reveals 3♥ |
| 46 | C7 | 2♥ | C9 | 3♥ | C7 reveals 9♣ |
| 47 | C9 | 3♥ 2♥ | C4 | 4♥ | C9 reveals 6♣ |
| 48 | C8 | J♣ | C10 | Q♥ | — |
| 49 | C8 | 5♣ 4♣ 3♣ 2♣ A♣ | C9 | 6♣ | — |
| 50 | C9 | 6♣ 5♣ 4♣ 3♣ 2♣ A♣ | C1 | 7♣ | — |
| 51 | C4 | 4♥ 3♥ 2♥ | C9 | Empty | — |
| 52 | C4 | 5♦ | C8 | 6♥ | — |
| 53 | C7 | 9♣ | C4 | 10♣ | C7 reveals K♦ |
| 54 | C5 | 10♦ | C10 | J♣ | — |
| 55 | C1 | 8♣ 7♣ 6♣ 5♣ 4♣ 3♣ 2♣ A♣ | C4 | 9♣ | COMPLETE ♣ (1/8) |
| 56 | C3 | 2♠ | C5 | 3♠ | — |
| 57 | C1 | 2♦ A♦ | C3 | 3♦ | — |
| 58 | C9 | 4♥ 3♥ 2♥ | C8 | 5♦ | — |
| 59 | C1 | 5♠ 4♠ 3♠ | C9 | Empty | — |
| 60 | C1 | 6♦ | C2 | 7♦ | — |
| 61 | C5 | 5♠ 4♠ 3♠ 2♠ | C2 | 6♦ | C5 reveals Q♦ |
| 62 | C5 | Q♦ | C7 | K♦ | C5 reveals 9♥ |
| 63 | C5 | 9♥ | C10 | 10♦ | — |
| 64 | C1 | 7♣ | C5 | Empty | — |
| 65 | C1 | 8♦ | C10 | 9♥ | C1 reveals K♥ |
| 66 | C5 | 7♣ | C10 | 8♦ | — |
| 67 | C1 | K♥ | C5 | Empty | C1 reveals K♣ |
| 68 | C1 | K♣ | C4 | Empty | C1 reveals 8♠ |
| 69 | C1 | 8♠ | C6 | 9♠ | C1 reveals 5♦ |
| 70 | C8 | 4♥ 3♥ 2♥ | C1 | 5♦ | — |
| 71 | — | Press L | — | — | Stock round 3; 2 left |

**Checkpoint after step 71:** C1: J♦ · C2: J♠ · C3: 6♣ · C4: 8♦ · C5: Q♠ · C6: 5♥ · C7: 4♦ · C8: 9♦ · C9: 8♥ · C10: Q♣. Completed suits: 1/8.


### Phase 4 — After stock round 3

| Step | From | Move | To | Target | Expected reveal / result |
|---:|---|---|---|---|---|
| 72 | C4 | 8♦ | C8 | 9♦ | — |
| 73 | C10 | Q♣ | C4 | K♣ | — |
| 74 | C3 | 6♣ | C10 | 7♣ | — |
| 75 | C2 | J♠ | C5 | Q♠ | — |
| 76 | C3 | 3♦ 2♦ A♦ | C7 | 4♦ | — |
| 77 | C1 | J♦ | C4 | Q♣ | — |
| 78 | C1 | 4♥ 3♥ 2♥ | C6 | 5♥ | — |
| 79 | C7 | 4♦ 3♦ 2♦ A♦ | C1 | 5♦ | — |
| 80 | C2 | 5♠ 4♠ 3♠ 2♠ | C10 | 6♣ | — |
| 81 | C1 | 5♦ 4♦ 3♦ 2♦ A♦ | C2 | 6♦ | C1 reveals A♣ |
| 82 | C1 | A♣ | C6 | 2♥ | — |
| 83 | C10 | 5♠ 4♠ 3♠ 2♠ | C1 | Empty | — |
| 84 | C2 | 7♦ 6♦ 5♦ 4♦ 3♦ 2♦ A♦ | C8 | 8♦ | — |
| 85 | C10 | 7♣ 6♣ | C2 | 8♥ | — |
| 86 | C1 | 5♠ 4♠ 3♠ 2♠ | C2 | 6♣ | — |
| 87 | C3 | K♦ | C1 | Empty | — |
| 88 | C4 | J♦ | C7 | Q♦ | — |
| 89 | C4 | K♣ Q♣ | C3 | Empty | — |
| 90 | C7 | K♦ Q♦ J♦ | C4 | Empty | C7 reveals 9♦ |
| 91 | C10 | 8♦ | C7 | 9♦ | — |
| 92 | C9 | 8♥ | C10 | 9♥ | — |
| 93 | C2 | 2♠ | C9 | 3♠ | — |
| 94 | C6 | A♣ | C9 | 2♠ | — |
| 95 | C6 | 2♥ | C2 | 3♠ | — |
| 96 | C9 | A♣ | C2 | 2♥ | — |
| 97 | C5 | Q♠ J♠ | C1 | K♦ | — |
| 98 | C9 | 2♠ | C6 | 3♥ | — |
| 99 | — | Press L | — | — | Stock round 4; 1 left |

**Checkpoint after step 99:** C1: K♠ · C2: Q♥ · C3: J♥ · C4: 6♥ · C5: J♦ · C6: A♠ · C7: 9♣ · C8: J♥ · C9: 10♥ · C10: 7♥. Completed suits: 1/8.


### Phase 5 — After stock round 4

| Step | From | Move | To | Target | Expected reveal / result |
|---:|---|---|---|---|---|
| 100 | C8 | J♥ | C2 | Q♥ | — |
| 101 | C9 | 10♥ | C2 | J♥ | — |
| 102 | C6 | 2♠ A♠ | C9 | 3♠ | — |
| 103 | C6 | 5♥ 4♥ 3♥ | C4 | 6♥ | — |
| 104 | C4 | 6♥ 5♥ 4♥ 3♥ | C10 | 7♥ | — |
| 105 | C10 | 9♥ 8♥ 7♥ 6♥ 5♥ 4♥ 3♥ | C2 | 10♥ | — |
| 106 | C8 | 9♦ 8♦ 7♦ 6♦ 5♦ 4♦ 3♦ 2♦ A♦ | C10 | 10♦ | — |
| 107 | C10 | 10♦ 9♦ 8♦ 7♦ 6♦ 5♦ 4♦ 3♦ 2♦ A♦ | C4 | J♦ | COMPLETE ♦ (2/8) |
| 108 | C8 | 5♦ | C4 | Empty | — |
| 109 | C9 | 5♠ 4♠ 3♠ 2♠ A♠ | C8 | 6♥ | — |
| 110 | C6 | Q♠ J♠ 10♠ 9♠ 8♠ | C1 | K♠ | — |
| 111 | C2 | Q♥ J♥ 10♥ 9♥ 8♥ 7♥ 6♥ 5♥ 4♥ 3♥ | C6 | K♥ | — |
| 112 | C3 | J♥ | C9 | Empty | — |
| 113 | C10 | J♣ | C3 | Q♣ | — |
| 114 | C9 | J♥ | C10 | Q♥ | — |
| 115 | C2 | A♣ | C9 | Empty | — |
| 116 | C2 | 2♥ | C6 | 3♥ | — |
| 117 | C8 | 2♠ A♠ | C2 | 3♠ | — |
| 118 | C6 | 2♥ | C8 | 3♠ | — |
| 119 | C9 | A♣ | C8 | 2♥ | — |
| 120 | C6 | K♥ Q♥ J♥ 10♥ 9♥ 8♥ 7♥ 6♥ 5♥ 4♥ 3♥ | C9 | Empty | — |
| 121 | C3 | K♣ Q♣ J♣ | C6 | Empty | — |
| 122 | C2 | 5♠ 4♠ 3♠ 2♠ A♠ | C3 | Empty | — |
| 123 | C4 | 5♦ | C2 | 6♣ | — |
| 124 | C9 | K♥ Q♥ J♥ 10♥ 9♥ 8♥ 7♥ 6♥ 5♥ 4♥ 3♥ | C4 | Empty | — |
| 125 | C8 | A♣ | C9 | Empty | — |
| 126 | C8 | 2♥ | C4 | 3♥ | — |
| 127 | C3 | 2♠ A♠ | C8 | 3♠ | — |
| 128 | C4 | 10♥ 9♥ 8♥ 7♥ 6♥ 5♥ 4♥ 3♥ 2♥ | C10 | J♥ | — |
| 129 | — | Press L | — | — | Stock round 5; 0 left |

**Checkpoint after step 129:** C1: 6♠ · C2: 3♦ · C3: 7♥ · C4: K♠ · C5: 5♣ · C6: 10♣ · C7: 8♣ · C8: 6♦ · C9: A♦ · C10: 2♠. Completed suits: 2/8.


### Phase 6 — After stock round 5

| Step | From | Move | To | Target | Expected reveal / result |
|---:|---|---|---|---|---|
| 130 | C10 | 2♠ | C2 | 3♦ | — |
| 131 | C7 | 9♣ 8♣ | C6 | 10♣ | — |
| 132 | C3 | 7♥ | C7 | 8♦ | — |
| 133 | C3 | 5♠ 4♠ 3♠ | C1 | 6♠ | — |
| 134 | C10 | Q♥ J♥ 10♥ 9♥ 8♥ 7♥ 6♥ 5♥ 4♥ 3♥ 2♥ | C4 | K♠ | — |
| 135 | C10 | A♥ | C4 | 2♥ | — |
| 136 | C9 | A♦ | C10 | 2♦ | — |
| 137 | C2 | 2♠ | C1 | 3♠ | — |
| 138 | C9 | A♣ | C1 | 2♠ | — |
| 139 | C10 | 2♦ A♦ | C2 | 3♦ | — |
| 140 | C10 | 3♣ | C3 | Empty | — |
| 141 | C2 | 3♦ 2♦ A♦ | C10 | 4♦ | — |
| 142 | C2 | 5♦ | C8 | 6♦ | — |
| 143 | C5 | 5♣ | C2 | 6♣ | — |
| 144 | C10 | 4♦ 3♦ 2♦ A♦ | C8 | 5♦ | C10 reveals 10♦ |
| 145 | C2 | 7♣ 6♣ 5♣ | C6 | 8♣ | — |
| 146 | C10 | 10♦ | C5 | J♦ | C10 reveals 4♣ |
| 147 | C10 | 4♣ | C6 | 5♣ | — |
| 148 | C2 | 9♥ 8♥ | C9 | Empty | — |
| 149 | C2 | 4♥ 3♥ 2♥ A♥ | C10 | Empty | — |
| 150 | C3 | 3♣ | C6 | 4♣ | — |
| 151 | C2 | 2♣ | C6 | 3♣ | C2 reveals 8♠ |
| 152 | C7 | 7♥ | C9 | 8♥ | — |
| 153 | C7 | 9♦ 8♦ | C5 | 10♦ | C7 reveals 9♠ |
| 154 | C2 | 8♠ | C7 | 9♠ | C2 reveals 10♥ |
| 155 | C2 | 10♥ | C3 | Empty | C2 reveals 6♠ |
| 156 | C9 | 9♥ 8♥ 7♥ | C3 | 10♥ | — |
| 157 | C8 | 6♦ 5♦ 4♦ 3♦ 2♦ A♦ | C9 | Empty | — |
| 158 | C8 | 5♠ 4♠ 3♠ 2♠ A♠ | C2 | 6♠ | — |
| 159 | C8 | 6♥ | C3 | 7♥ | — |
| 160 | C8 | 7♠ | C7 | 8♠ | C8 reveals 7♠ |
| 161 | C1 | A♣ | C6 | 2♣ | COMPLETE ♣ (3/8) |
| 162 | C1 | 6♠ 5♠ 4♠ 3♠ 2♠ | C7 | 7♠ | — |
| 163 | C2 | 6♠ 5♠ 4♠ 3♠ 2♠ A♠ | C8 | 7♠ | C2 reveals 10♠ |
| 164 | C8 | 7♠ 6♠ 5♠ 4♠ 3♠ 2♠ A♠ | C1 | 8♠ | C8 reveals Q♦; COMPLETE ♠ (4/8) |
| 165 | C2 | 10♠ | C1 | J♠ | C2 reveals 5♥ |
| 166 | C5 | J♦ 10♦ 9♦ 8♦ | C8 | Q♦ | — |
| 167 | C2 | 5♥ | C3 | 6♥ | — |
| 168 | C10 | 4♥ 3♥ 2♥ A♥ | C3 | 5♥ | — |
| 169 | C4 | Q♥ J♥ 10♥ 9♥ 8♥ 7♥ 6♥ 5♥ 4♥ 3♥ 2♥ A♥ | C5 | K♥ | COMPLETE ♥ (5/8) |
| 170 | C1 | Q♠ J♠ 10♠ | C4 | K♠ | — |
| 171 | C8 | Q♦ J♦ 10♦ 9♦ 8♦ | C1 | K♦ | C8 reveals A♠ |
| 172 | C8 | A♠ | C7 | 2♠ | C8 reveals 7♦ |
| 173 | C8 | 7♦ | C1 | 8♦ | — |
| 174 | C7 | 9♠ 8♠ 7♠ 6♠ 5♠ 4♠ 3♠ 2♠ A♠ | C4 | 10♠ | COMPLETE ♠ (6/8) |
| 175 | C3 | 10♥ 9♥ 8♥ 7♥ 6♥ 5♥ 4♥ 3♥ 2♥ A♥ | C4 | J♥ | COMPLETE ♥ (7/8) |
| 176 | C9 | 6♦ 5♦ 4♦ 3♦ 2♦ A♦ | C1 | 7♦ | COMPLETE ♦ (8/8) |

## Final verification

All five stock rounds dealt. All 10 columns empty. All eight suits completed. No cards remaining.
