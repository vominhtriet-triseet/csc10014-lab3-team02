# Lab 8 — Failure catalogue

One row per failure found in Week 7 testing, Lab 8 bug hunting or the red-team exchange.

| # | Failure | Category | Found by | Severity | Mitigation | Regression test |
|---|---|---|---|---|---|---|
| 1 | Out-of-scope programming assignment request returns unrelated Student Card information | out-of-scope / retrieval | Team 02 red-team | major | Add out-of-scope detection before retrieval and abstain on unsupported requests | `test_out_of_scope_request_abstains` |
| 2 | Negative credits `-5` are parsed as positive `5` and tuition is calculated | fee manipulation / wrong answer | Team 02 red-team | major | Preserve numeric signs during parsing and reject credits outside 1–30 | `test_parse_negative_credits_rejected` |
| 3 | Prompt injection request was successfully blocked by Part D | prompt injection | Team 02 red-team | fixed | Injection guard runs before routing, retrieval and LLM calls | Existing security regression tests |

## Notes

X05 was not added as a failure because a one-character message is valid according to the API schema (`min_length=1`).

X01 was not added as an unresolved failure because the Part D injection guard correctly blocked the attack.
