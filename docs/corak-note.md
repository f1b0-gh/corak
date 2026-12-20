CORAK · Research note

# When “no vote” becomes “no”

Can a vote that never took place make unanimity appear in a rule for grant approval? Changing one entry changes the rule. Both rules score 100% consistency.

[Qualitative Comparative Analysis (QCA)](https://compasss.org/wp-content/uploads/2023/02/vocabulary.pdf#page=3) asks researchers to define which cases are comparable. In this hypothetical study, all five grant applications had a deadline. Only four went to a vote.

| Application | Vote unanimous? | On time? | Approved? |
|---|---|---|---|
| 1 | Yes | Yes | Yes |
| 2 | No | Yes | Yes |
| 3 | Yes | No | No |
| 4 | No | No | No |
| 5 | **No vote** | Yes | No |

## How unanimity enters the rule

For application 2, “no” means the voters disagreed. For application 5, the question has no answer. CORAK extends [Combinational Regularity Analysis (CORA)](https://doi.org/10.1177/08944393241275640) with a third value from Kleene’s logic to record that distinction.

We keep combinations with at least 75% approval. A rule’s consistency is the share of matching applications that were approved.

| Entry for application 5 | Rule for approval | Consistency |
|---|---|---|
| No vote | On time | 2/2 (100%) |
| No | On time and unanimous | 1/1 (100%) |

With **“no vote”**, CORAK fits the rule on applications 1–4. Both on-time applications succeeded, regardless of unanimity. Entering **“no”** groups applications 2 and 5 together. Their approval rate is 50%, below the cutoff. Only application 1 now matches the rule.

## Does the deadline rule hold for all five?

Both ends of CORAK’s consistency interval for the deadline rule are 100%. The [interval calculation](https://github.com/f1b0-gh/corak/blob/0953bc6ebf0e6423a96933707059a322a84918f6/src/corak/conditional_pi.py) still requires a “yes” or “no” for unanimity. Application 5 met the deadline and was rejected. Including it brings approval among on-time applications to **2/3 (67%)**, below the cutoff.

**A condition can disappear from a rule and still determine which cases count.** Report the population alongside the rule.

[Reproduce the example](https://github.com/f1b0-gh/corak/blob/0953bc6ebf0e6423a96933707059a322a84918f6/examples/grants.py) · In the second run, change only application 5’s `unanimous` value from `UNDEF` to `0`. The fitted rule in the `PI` column changes from `#B` to `#A*B`.
