# CORAK

**Was the vote unanimous?** A split vote means “no”. If no vote took place, the question doesn’t apply.

CORAK is a Python extension to [Combinational Regularity Analysis (CORA)](https://doi.org/10.1177/08944393241275640). It uses Kleene’s three-valued logic to distinguish **yes** (`1`), **no** (`0`) and **inapplicable** (`-1`).

The research note [When “no vote” becomes “no”](docs/corak-note.md) shows how one coding choice makes unanimity appear in a rule for grant approval. Both versions score 100% consistency, yet they cover different applications.

## Run the example

With Git, [uv](https://docs.astral.sh/uv/) and a C++14 compiler installed, run these commands from the repository root.

```sh
uv run --locked python examples/grants.py
uv run --locked pytest -q
```

## Which cases count?

CORAK fits rules on cases with fully defined inputs and outcomes. It explores hypothetical values for undefined inputs one case at a time.

A condition can disappear from a rule and still exclude cases from its [consistency calculation](src/corak/conditional_pi.py). The [example](examples/grants.py) shows how to check the rule on a wider population.

[TYCA](https://github.com/f1b0-gh/tyca) checks whether simplifying a rule changes which cases count. [DTYCA](https://github.com/f1b0-gh/tyca#three-scientific-results) asks what the evidence supports and what to measure next.

[GNU GPL v3](LICENSE)
