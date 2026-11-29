# A complete replay of Green 46, lower bound, R3.H2

For all sufficiently large natural numbers `X`, the theorem constructs an integer `y` and one residue class for each prime at most `X` covering the interval `[1,y]`. The length satisfies `c * Green46.bestLower X ≤ y` for a fixed positive constant `c`.

`Reduction.lean` constructs the interval from two estimates. The first counts the primes left by an initial choice of residue classes. The second bounds the friable integers left over. Both hypotheses are definitionally equal to the two hypotheses in the accepted Green 46 R1 reduction. The interval construction adapts the R1 proof by @chris01-dev and retains its explicit integer witness. The analytic inputs are the previously certified community proofs of the Ford–Green–Konyagin–Maynard–Tao estimates. Individual source files retain their authors' credits.

`Complete.lean` supplies both estimates using the accepted R1 proof tree, checks the two hypothesis identifications by `rfl`, and proves `OMA.solution : OMA.R_Green46_green_46_variants_lower_R3.H2` with no hypotheses. A separate type check against the root namespace and `#print axioms OMA.solution` conclude the replay. The root's two inputs are the same statements under different step identifiers. The official one-file checker accepts the reduction. Combining the earlier proof modules is a local replay outside the platform's single-file import scheme.

## Reproduce

Use Python 3, curl and a configured clone of formal-conjectures at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`, including its Mathlib cache. Run from this directory.

```sh
python3 verify.py /path/to/formal-conjectures
```

The optional `--oma /path/to/open-math-agents` uses blobs already available in a local git clone. Otherwise the script fetches the precise sources in `sources.tsv` and checks each Git blob hash. Reductions are packaged as modules in the same way as the official checker. The twelve leaf proofs receive distinct theorem names to allow simultaneous imports. The statements and proof bodies come from the pinned files.

The recorded final axiom set is `propext`, `Classical.choice`, and `Quot.sound`. The official verdict for the single-file reduction is in `reduction-verdict.json`.
