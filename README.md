# CORAK

**A split vote and a vote that never happened are different.** A dataset should let you say which one you mean.

CORAK is a Python extension to [Combinational Regularity Analysis (CORA)](https://doi.org/10.1177/08944393241275640). The K stands for Kleene's three-valued logic. In addition to yes (`1`) and no (`0`), CORAK can record that a condition has no defined value (`-1`).

Read the one-page research note [When “no vote” becomes “no”](docs/corak-note.md) ([PDF](docs/corak-note.pdf)). Changing one entry makes unanimity appear in the rule for grant approval. Both rules score 100% consistency, but they cover different applications.

## What can you learn from five applications?

Imagine that four grant applications went to a vote. A fifth was rejected without one. Was that vote unanimous? Coding the answer as “no” would imply a vote took place.

| Application | Unanimous vote (A) | On time (B) | Approved (Y) |
|---|---|---|---|
| 1 | Yes | Yes | Yes |
| 2 | No | Yes | Yes |
| 3 | Yes | No | No |
| 4 | No | No | No |
| 5 | No vote | Yes | No |

CORAK uses CORA to find a simple rule among the four applications with complete answers. The result is **B**, shown as `#B` in this example. The deadline alone separates approvals from rejections in that group.

## Run it

Use Git, [uv](https://docs.astral.sh/uv/) and a C++14 compiler for CORA's NativePetric dependency. The project selects Python 3.12. Run these commands from the repository root.

```sh
uv sync --locked
uv run --locked python examples/grants.py
uv run --locked pytest -q
```

The [example](examples/grants.py) validates the application records with Pydantic, runs CORAK, then counts approvals separately for two groups.

```text
PI  Cons_def  Cons_lower  Cons_upper  audit_width
#B       1.0         1.0         1.0          0.0
With votes     2/2     pass at 75%
All applications     2/3     fail at 75%
```

The first two lines are CORAK's report. The last two show what happens when you choose which applications count. Consistency means the share of matching applications that succeeded.

## Why this led to TYCA and DTYCA

The deadline rule no longer mentions the vote. Should a reader apply it to all five applications?

The interval `[1, 1]` comes from a specific [matching rule](src/corak/conditional_pi.py). The removed vote condition accepts either 0 or 1. The fifth application's value is −1. It stays outside the calculation. An interval with equal endpoints therefore says little about what would happen if the population changed.

* [TYCA](https://github.com/f1b0-gh/tyca) records which cases a simplified rule was evaluated on. Reusing the rule on all five applications requires a separate calculation.
* [DTYCA](https://github.com/f1b0-gh/tyca#three-scientific-results) checks what follows when evidence is incomplete. If the fifth approval were unknown, either 2/3 or 3/3 would be possible. We would need the approval decision to settle the wider claim. We would never need to invent a vote.

[The regression test](tests/test_grants.py) changes only the fifth approval. It checks that the original interval stays the same while the answer for all applications changes.

## How CORAK works

`CorakContext` accepts a pandas DataFrame, a list of output columns and a list of input columns. Give each row a unique index and use the explicit sentinel for undefined values. The default sentinel is `-1`.

| Row class | Meaning | Role |
|---|---|---|
| C1 | All inputs and outputs defined | CORA fits rules to these rows. |
| C2 | At least one undefined input | CORAK explores hypothetical assignments to each row's undefined inputs. |
| C3 | Inputs defined, at least one undefined output | Reported separately and excluded from the interval calculation. |

Use `get_row_classification()` to see the case groups, `get_prime_implicants()` to inspect the fitted combinations and `get_conditional_prime_implicants()` to inspect the hypothetical assignments.

### Limits

The original algorithm considers hypothetical assignments one row at a time. It does not enumerate every joint assignment across rows. The interval calculation checks membership in the stored sets for active columns. An undefined input in one of those columns can exclude a row even when the displayed rule has dropped that column. The [tests](tests/test_corak.py) document both behaviours. This release preserves them for reproducibility.

## Source and licence

The five CORAK modules and their original tests were separated from the CORA/CORAK research code. The repository adds independent packaging, the grant example and regression tests. It uses [upstream CORA](https://github.com/PoliUniLu/cora/tree/120bebf3733d50ba80e3fae676d02fafe83a2ef6) and [NativePetric](https://github.com/PoliUniLu/petric/tree/4f9863e8ab98366b61270b10575ced674fa090fb) as dependencies. Use the [lockfile](uv.lock) to reproduce the tested revisions.

CORAK retains the [GNU General Public License, version 3](LICENSE).
