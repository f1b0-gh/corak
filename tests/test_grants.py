"""Check which question the interval answers on the grant example."""

import pytest
from pydantic import ValidationError

from examples.grants import Application, fit, score, study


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


def test_recoding_no_vote_as_no_changes_the_rule_at_perfect_consistency():
    rows = study()
    original = fit(rows).get_consistency_intervals()
    rows[4] = Application.model_validate({**rows[4].model_dump(), "unanimous": 0})
    recoded = fit(rows).get_consistency_intervals()

    columns = ["PI", "Cons_def", "Cons_lower", "Cons_upper"]
    assert original[columns].values.tolist() == [["#B", 1.0, 1.0, 1.0]]
    assert recoded[columns].values.tolist() == [["#A*B", 1.0, 1.0, 1.0]]


def test_missing_approval_cannot_enter_the_observed_count():
    with pytest.raises(ValidationError):
        study(-1)
