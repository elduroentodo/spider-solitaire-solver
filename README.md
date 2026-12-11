# Four-suit Spider Solitaire solver

A real fixed-deal Spider Solitaire challenge solved with heuristic beam search in C++ and an independent Python replay validator. The original deal was reconstructed by revealing cards over several attempts, then solving from the beginning with all card locations known.

## Result

| Metric | Result |
|---|---:|
| Cards | 104 / 104 cleared |
| Completed suits | 8 / 8 |
| Transfers | 171 |
| Stock deals | 5 |
| Total actions | 176 |
| Undo required | 0 |

This is a verified **winning** route, not a proven shortest route. The exact deal is provided so the result can be reproduced without the original game or screenshots. The deepest ace of clubs in C1 was inferred from the complete two-deck inventory.

## Try the solution

- [Human-readable roadmap](docs/roadmap.md): exact columns, cards, expected reveals, and deal checkpoints.
- [Interactive checklist](docs/index.html): open locally in a browser, or serve the `docs/` folder through GitHub Pages. Progress is stored locally in the browser.
- [Raw winning move sequence](solutions/fixed-deal-win.txt).

### Verify the saved win

Python 3, standard library only. From the repository root:

```sh
python3 tools/verify.py
```

Expected first line:

```text
PASS: 176 actions, 171 transfers, 5 deals, 8 suits, 104 removed
```

The validator checks the card inventory after every action, verifies descending same-suit transfers, destination ranks, automatic reveals and removals, stock-dealing restrictions, and the empty final tableau.

### Build and run the search

A C++17 compiler is required. On Linux/macOS with GCC or Clang:

```sh
mkdir -p build
c++ -O3 -std=c++17 src/solver.cpp -o build/spider_solver
./build/spider_solver 2200 3 104 32 build/road < data/fixed-deal.txt
```

Arguments: beam width, scoring mode (1–3), tie-breaking seed, per-stock depth, and output prefix. The example parameters are reconstructed from the successful search log. The search is computationally intensive and results can vary with compiler/library tie ordering. A fresh full search is not required to validate the saved winning route. A successful run writes `build/roadWIN.txt` and a best-so-far file; it exits 1 when its search budget is exhausted without a win.

```sh
python3 tools/verify.py --route build/roadWIN.txt
```

## Algorithm

1. Model each column as a sequence of encoded cards, marking face-down cards separately. Enumerate legal moves of exposed single cards and descending same-suit runs.
2. Apply moves, flip newly exposed cards, and automatically remove complete king-to-ace same-suit runs.
3. Score candidate states using suited runs, exposed cards, empty columns, rank availability, and completed suits.
4. Use a bounded beam at each stock stage, keeping alternate legal deal positions for the next stock round. Hash board states to avoid repeat exploration. After the last stock deal, equivalent column permutations can be merged.
5. Record parent pointers to reconstruct the winning sequence. Independently replay that sequence with the Python validator.

## Deal format

`data/fixed-deal.txt` has 10 tableau lines (columns left to right), each with hidden cards from deepest to nearest, then `/`, then exposed cards from top to bottom. The next five lines contain ten stock cards each, dealt from C1 to C10. Use ranks `A23456789TJQK` (`T` = 10) and suits `cdhs` (clubs, diamonds, hearts, spades). Every rank/suit combination occurs twice.

## Limitations

- This is a **perfect-information** solver: it uses the full deck order, including hidden and stock cards. It does not predict unknown cards or guarantee a solution for arbitrary deals.
- Beam search is heuristic and bounded; failure to find a win is not a proof of impossibility. Hash-based deduplication has a theoretical collision risk.
- The solver is a command-line research prototype, not a polished game or screen-reading bot. No external dependencies are needed besides a C++ compiler and Python.

## Project structure

```text
src/solver.cpp                  C++ beam search
tools/verify.py                Independent Python replay validator
data/fixed-deal.txt             Complete 104-card deal
solutions/fixed-deal-win.txt    Verified solution
solutions/search-log.txt       Original successful search log
docs/roadmap.md                 Human-readable solution
docs/index.html                 Offline interactive checklist
.github/workflows/verify.yml    CI checks
```
