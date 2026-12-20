"""Check which question the interval answers on the grant example."""

import pytest
from pydantic import ValidationError

from examples.grants import fit, score, study


@pytest.mark.parametrize("fifth", [0, 1])
def test_same_restricted_rule_different_wider_answer(fifth):
    rows = study(fifth)
    context = fit(rows)
    assert (context.n_c1, context.n_c2, context.n_c3) == (4, 1, 0)
    (solution,) = context.get_irredundant_sums()
    (prime,) = solution.system
    assert tuple(prime.raw_implicant) == ({0, 1}, {1})
    interval = context.get_consistency_intervals()
    assert interval[["Cons_lower", "Cons_upper"]].values.tolist() == [[1.0, 1.0]]
    assert score(rows, require_vote=True) == (2, 2)
    assert score(rows, require_vote=False) == (2 + fifth, 3)


def test_missing_approval_cannot_enter_the_observed_count():
    with pytest.raises(ValidationError):
        study(-1)
