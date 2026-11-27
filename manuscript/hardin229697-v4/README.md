# Proof of Hardin's recurrence for two-defect strips

Haobo Ma (ChronoAI Pte Ltd, Singapore), then Wenlin Zhang (National University of Singapore; ChronoAI Pte Ltd, Singapore).

## Results

For canonical three-colourings of a 4-by-n horizontal–antidiagonal strip with exactly two equal-colour bonds, the note proves Hardin's nine-term recurrence in OEIS A229697, revision 10 (8 April 2021), Formula, for every n ≥ 18. Its reduced generating-function denominator is (1−9x+15x²−6x³)³. Order nine is minimal, and the recurrence residual at n=17 is 62208.

Table 1 gives exact rational generating functions, minimum eventual recurrence orders and sharp onsets for fixed rows 1–4 and fixed columns 2–4 of A229694. Column 1 is zero. The formulas for R₂, C₃ and C₄ prove the empirical generating functions of R. J. Mathar (29 September 2013) in A229695, A229689 and A229690, respectively, together with Hardin's recurrences in those entries. The path families recover the explicit formulas in Sloane's A002700 and A052482, with Barker's recurrence formulas credited. The column-two identification is A002700(h−1), not A002700(h+1). The constant-colour exception A(1,3)=1 is included explicitly. A final corollary applies the standard transfer-matrix method to every fixed height and defect budget.

## Build the PDF

Use Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively use a standard TeX installation with the packages named in the source:

```sh
pdflatex -interaction=nonstopmode -halt-on-error note.tex
pdflatex -interaction=nonstopmode -halt-on-error note.tex
```

The bibliography is inside `note.tex`; no BibTeX step is needed. Keep `certificate_core.py` beside the main source because the appendix includes it.

## Exact arithmetic

Python 3.10 or later suffices; the programs have no third-party dependencies.

```sh
python3 certificate_core.py
python3 verify.py --oeis-table oeis-b229697.txt --write certificate.json > verification.json
python3 verify_siblings.py --write sibling-certificate.json
```

The first program prints 42 zeros. The second checks all 6,561 labelled column pairs, the 42-coordinate vector identity, an unquotiented transfer through length 30, exhaustive canonical counts through length 3, and the 210-term A229697 table. Its structured output and complete certificate are included.

The third program constructs all seven row/column transfers, checks every labelled transition pair, proves the finite matrix identities used by the Cayley–Hamilton argument, checks reduced denominators by rational Euclidean division, and records the sharp-onset residuals. It checks nineteen canonical enumerations with height ≤ 4, length ≤ 6 and at most 12 cells; all available A229694 entries in the covered rows and columns; and all 210 terms of each of A229696 and A229697. The all-index conclusions use the matrix propagation proofs in the note.

## Lean declaration coverage

At revision `ce43a5c56872828d361b7cc33f39baf7fb3c38e7`, the PDF links directly to two `.lean` files:

- `HardinA229697Strip.result` proves the literal canonical width-four recurrence at indices m+18 for every natural m. Its `finite_certificate` establishes the exact-budget transfer and forward-vector identities.
- `HardinA229696Strip.result` proves the literal canonical width-three recurrence at indices m+11 for every natural m, with its corresponding `finite_certificate`.

The generating functions, minimality, sharp onsets, other sibling recurrences, indexing correction and arbitrary-budget rationality are written proofs with the specified exact arithmetic identities. Those conclusions are not identified with either Lean recurrence declaration.

## Contents and sources

`note.tex` is the sole main document. The Python files implement its finite certificates; `certificate.json`, `verification.json` and `sibling-certificate.json` give their exact outputs. `metadata.json` describes the note. `MANIFEST.sha256` binds the source members.

The three `oeis-b*.txt` files are R. H. Hardin's tables from https://oeis.org/A229694/b229694.txt, https://oeis.org/A229696/b229696.txt and https://oeis.org/A229697/b229697.txt, obtained 19 November 2026. `sources/` contains the eight cited OEIS entry snapshots: A229695 and A229690 at the public oeis/oeisdata revision `385abf229043514377c94f5581b129e815103c34`, and the other six at `571197984aeda7b8b680fe3a1f6a43f9898cd441`. In A229694, the fixed rows and columns numbered 5–7 are outside the results of this note.

## License

The note and original accompanying code are CC BY 4.0 (Creative Commons Attribution 4.0 International). The OEIS tables retain their attribution to R. H. Hardin and the OEIS Foundation Inc. and the source terms at https://oeis.org/wiki/The_OEIS_End-User_License_Agreement.
