# Can a square drainage basin beat 0.63?

[12-page note](proof.pdf) · [source](proof.md) · [research record](log.md) · [34 selected technical events](trace.jsonl)

Newly posed question, motivated by the optimal channel network literature. One unit of rain per site, square lattice, four neighbors, corner outlet. Minimize the sum of square roots of upstream populations on the links used. Is the coefficient of area times the natural log of side length **strictly below 0.63**?

![Original refinement, two redirected tributaries and compressed pattern](routing.png)

The outlet is at left. Orange marks rerouted water. The edges of the diamonds are boundaries, **not** diagonal channel links. Each horizontal or vertical arrow represents a collection task, which can itself be subdivided. The pattern in C is for diamonds **without** external input.

Proposed results: the unrestricted coefficient exists and lies in [0.5, 0.632030). Shortest-path drainage costs at least 1/√2 at leading order. The note gives a bounded finite-size remainder and an interpolation formula under a budget on the total number of steps away from the outlet. These do not decide 0.63.

## Reproduce

Python 3.12.3 with assertions on. The two proofs of the numerical bound and the checker use only the standard library.

~~~sh
python audit.py
python tests.py
python near.py
python check.py example.json
~~~

* [audit.py](audit.py) traces each of the 64 sources independently. It checks the full load table, the improvement from the two changes, and the baseline and updated coefficients using chord and midpoint bounds. All decisions use rational arithmetic. Printed decimals are for inspection.
* [tests.py](tests.py) exhausts all assignments on sides 2 and 3, compares independent flow counts and tests the tube estimates. It also checks terminal costs at finite depths, invalid data and upper rounding for fractional input.
* [near.py](near.py) tests a small collection of reorientations with different routing priorities. It cannot prove a lower bound.
* [check.py](check.py) uses [model.py](model.py) for square-root, series and logarithm enclosures. The [example](example.json) gives 0.632029657039 after rounding the upper bound up. Its expected return is **TARGET NOT CERTIFIED**, exit 1. Only **STRICT DESIGN**, exit 0, certifies success at 0.63. Malformed designs are rejected.
* [design.py](design.py) recreates the example. [figure.py](figure.py) recreates the figure with Matplotlib 3.11.2. The printed certificate in Section 10 gives the full list in the required order.

## Two independent input formats

1. A finite grid. For example: `{"grid":[".W","SW"]}`. Rows run from south to north; entries run from west to east. Use a dot at the southwest corner only. E/W increment/decrement the first coordinate and N/S the second. Each row must be a string of length equal to the number of rows, at least two. A certificate must use a tree; all paths end at the outlet. The checker bounds the energy divided by the number of sites and the natural log of side length. Section 2 explains why a strict design is sufficient and a finite witness would exist for any strict improvement (not necessarily at the supplied rounding precision).
2. A recursive pattern. Use keys `diamond` (power of two at least two) and `arrows` (list of [u,v,a,b] integer tuples in the closed square from zero to that side). A tuple goes from (u,v) to (a,b) in rotated coordinates. These are opposite corners of a proper aligned dyadic subsquare. The squares must tile the parent, and the directed graph must be acyclic with sole sink (0,0). All incoming water at each vertex goes through the **first** outgoing arrow in the list; other outgoing cells start with no external water. Each cell adds its own area to its output. A nonempty external input to a parent uses ordinary subdivision instead. Sections 7–11 give the proof.

The checker is a sufficient upper-bound test. An inconclusive output on a template does not exclude a better implementation or another pattern.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) contributed equally, including supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivation, code and writing. Original text and data [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), code [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
