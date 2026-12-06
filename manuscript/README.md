# Bernáth's rounded recurrences: exponential rates for power norms

Part I proves the general integer-power asymptotic, escape criteria, signed memory-three
behavior, and A114833/A114834 ratio. Part II derives the exact square-root classification,
the A104863 counterexample, the area and defect limits, and the algebraic companion results.

## Build

Build `note.tex` with Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively run `pdflatex note.tex` twice. The bibliography is in the TeX
file, with no external figure or bibliography dependency. If replacing it
with an external BibTeX database, run the usual pdflatex/bibtex sequence.

## Exact checks

Python 3.10 or later, standard library:

```sh
python3 verify.py > actual-checks.json
diff -u checks.json actual-checks.json
python3 verify_rounding.py > actual-rounding-checks.json
diff -u rounding-checks.json actual-rounding-checks.json
```

The first checker covers the original 512-term sequences, displayed source
terms, rational bounds and algebraic companions. The second covers the
rounding equilibria through height 100, all 609 combinations of rounding rule
and nondecreasing initial tuple with entries from 0 through 5, and the
2048-term parity prefixes. These finite checks accompany the infinite proofs.

The 100000-term parity calculation uses C++17 and the GNU Multiple Precision
Arithmetic Library, including its development headers:

```sh
g++ -O2 -std=c++17 parity.cpp -lgmpxx -lgmp -o parity
./parity 100000 > actual-parity-checks.json
python3 -c 'import json; assert json.load(open("actual-parity-checks.json")) == json.load(open("parity-checks.json"))'
./parity 2048 > parity-2048.json
python3 -c 'import json; assert json.load(open("parity-2048.json"))["sequences"] == json.load(open("rounding-checks.json"))["python_parity"]'
```

No floating-point square root is used. Equality counts use all pairs in the
prefix at each lag. `C_h = 2 E_h - 1` is an uncentered sign-product average.
The parity results are finite statistics, not proofs of limiting frequencies,
independence or normality.

## Mathematical coverage

The pinned declaration `D5.S1.Recurrence.OEISA400645.result` in
<https://github.com/the-omega-institute/trureturing/blob/6974dba01daa1a25cc74b87a86c191e95fe2c681/D5/S1/Recurrence/OEISA400645.lean>
proves the original nearest-integer sequence's existence, its consecutive-ratio
limit, and the largest-real-octic-root characterization. Its private
`square_asymptotic` lemma gives a positive normalized-square limit.

The declaration `D5.S1.Recurrence.OEISA400644.result` in
<https://github.com/the-omega-institute/trureturing/blob/6974dba01daa1a25cc74b87a86c191e95fe2c681/D5/S1/Recurrence/OEISA400644.lean>
proves the original nearest-integer sequence's existence, uniqueness,
positivity, ratio limit, and largest-positive-sextic-root characterization.

The floor/ceiling classification, bounded-error extensions, quadratic-form
limits and algebraic companions have written proofs in `note.tex`. The parity
table and integer-arithmetic examples are finite checks in the programs above.

Creators: Haobo Ma (ChronoAI Pte Ltd, Singapore), then Wenlin Zhang
(National University of Singapore; ChronoAI Pte Ltd, Singapore).
License: Creative Commons Attribution 4.0 International (`cc-by-4.0`).
Cited sources retain their applicable terms.

## General power-norm arithmetic

Python 3.10 or later and its standard library suffice:

```sh
python3 verify_power.py --output actual-power-checks.json
python3 -c 'import json; assert json.load(open("actual-power-checks.json")) == json.load(open("power-checks.json"))'
```

The deterministic output records:

- 32,920 integer-root comparisons between independently implemented binary
  search and Newton iteration, including large perfect-power boundaries.
- 124 exact polynomial projection-identity cases, with memories 2 through 64
  in family A and 4 through 64 in family B.
- 15,516 escape-classification cases: every nondecreasing tuple with entries
  0 through 4, memories 2 through 6 for A and 4 through 6 for B, powers 1
  through 6, and each of the three rounding rules.
- 1,008 signed memory-three cases with entries 0 through 5, powers 1 through
  6, all three rounding rules and 128 terms.
- Displayed OEIS prefixes, exact floor traps, ceiling escape certificates,
  the critical nearest-integer examples, and 512-term prefixes for each of
  A063827, A400644, A400645, A114833 and A114834.

For the three square-root rates, exact rational isolating intervals have
width `2^(-90)`. Their numerators are encoded as arrays of base-10,000 digits,
most significant first; each denominator is the indicated power of two.
The sequence hashes use the comma-separated decimal terms, with no spaces
or terminating newline.

