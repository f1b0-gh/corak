"""Run the five-application example shared with TYCA."""

from typing import Annotated

import pandas as pd
from pydantic import BaseModel, ConfigDict, Field

from corak import CorakContext, UNDEF

Bit = Annotated[int, Field(ge=0, le=1)]


class Application(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", frozen=True)

    unanimous: int = Field(ge=UNDEF, le=1)
    on_time: Bit
    approved: Bit


def study(fifth_outcome: int = 0) -> list[Application]:
    return [
        Application(unanimous=1, on_time=1, approved=1),
        Application(unanimous=0, on_time=1, approved=1),
        Application(unanimous=1, on_time=0, approved=0),
        Application(unanimous=0, on_time=0, approved=0),
        Application(unanimous=UNDEF, on_time=1, approved=fifth_outcome),
    ]


def fit(rows: list[Application]) -> CorakContext:
    frame = pd.DataFrame(
        [(r.unanimous, r.on_time, r.approved) for r in rows], columns=["A", "B", "Y"]
    )
    return CorakContext(frame, output_labels=["Y"], input_labels=["A", "B"], inc_score1=0.75)


def score(rows: list[Application], *, require_vote: bool) -> tuple[int, int]:
    """Independently count outcomes for B on an explicitly chosen population."""
    matches = [
        r for r in rows if r.on_time and (not require_vote or r.unanimous != UNDEF)
    ]
    return sum(r.approved for r in matches), len(matches)


def main() -> None:
    rows = study()
    context = fit(rows)
    print("A = unanimous vote, B = on time, Y = approved")
    print(context.get_consistency_intervals().to_string(index=False))
    for label, require_vote in [("With votes", True), ("All applications", False)]:
        successes, total = score(rows, require_vote=require_vote)
        result = "pass" if 4 * successes >= 3 * total else "fail"
        print(f"{label}     {successes}/{total}     {result} at 75%")


if __name__ == "__main__":
    main()
