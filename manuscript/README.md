# Power-norm recurrences and rounding

This package accompanies *Rounding preserves the exponential rate of divergent
power-norm recurrences*, dated 8 December 2026, by Haobo Ma and Wenlin Zhang.

## Main statement

For integer powers `k >= 1`, the positive family with memory `m >= 2` and the
signed family with memory `m >= 4` have the following property: every divergent
orbit from nondecreasing nonnegative integer data, under floor, nearest integer
or ceiling rounding, satisfies `x_n = C Lambda^n + O(1)`, where `C > 0` and
`Lambda = R^(1/k)`. The characteristic polynomial for the powers determines `R`.
Theorem 1 gives the precise statement and its proof.

Proposition 5 gives a complete height criterion in the positive family and a
finite decision procedure using the entire tuple in the signed family.
Proposition 6 treats the signed memory-three case: divergent integer orbits
eventually have alternating constant increments and ratio limit one. Floor
rounding with `k >= 2` always becomes constant in that critical case.
Proposition 7 gives the different common limiting ratio of A114833 and A114834.

These asymptotic statements have written proofs in `note.tex`. The program
provides exact finite arithmetic checks, not proofs of the infinite limits.

## Build the PDF

The source is self-contained and uses an inline bibliography, with no figures
or external data dependencies. With Tectonic 0.17.0 installed:

```sh
tectonic note.tex
```

Alternatively, with a standard LaTeX installation:

```sh
pdflatex note.tex
pdflatex note.tex
```

## Reproduce the finite checks

Python 3.10 or later and its standard library suffice:

```sh
python3 verify.py --output actual-checks.json
python3 -c 'import json; assert json.load(open("actual-checks.json")) == json.load(open("checks.json"))'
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

`metadata.json` states the authors, licence and scope.
Public scientific references and their precise locations are in `note.tex`.

## Licence

Creative Commons Attribution 4.0 International (`cc-by-4.0`).
The cited sources retain their applicable terms.
