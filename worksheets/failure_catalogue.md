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
# Failure Catalogue — Part E

The uploaded `user_test_observations.md` worksheet contains no filled-in tester observations.
These three regression scenarios are therefore based on the exact Lab 7 usability task
(thesis registration with 118 credits; replacing a lost student card) and the repository's
existing evaluation case for tuition calculation. Replace or supplement them with the
tester's actual observations before submission if you have them.

| ID | Failure / user impact | Category | Severity | Mitigation implemented | Regression test |
|---|---|---|---|---|---|
| E-01 | A student asking about thesis registration with 118 credits may misunderstand the eligibility threshold. | Incorrect / incomplete rule answer | Major | Retrieve the official H26#5.3 rule and require the answer to preserve both the 120-credit and GPA 2.0 conditions. | `test_thesis_question_with_118_credits_explains_120_credit_threshold` |
| E-02 | A student who lost a card may not know where to go, the replacement fee, or the processing time. | Missing service information | Major | Retrieve the official S26#3 service entry and check its office, room, fee, and turnaround details in the answer. | `test_lost_student_card_gives_replacement_office_and_fee` |
| E-03 | Tuition may be under-calculated if retake credits are omitted from the total. | Incorrect fee calculation | Major | Calculate fees with the deterministic tuition tool: 18 regular credits plus 2 retake credits at 1.5× the regular rate. | `test_tuition_includes_two_retake_credits_in_total` |

## Verification

- Thesis rule: `H26#5.3` states at least 120 accumulated credits and a cumulative GPA of at least 2.0.
- Lost card: `S26#3` states Student Affairs, room I.102, 50,000 VND, ready in 3 working days.
- Tuition: `(18 × 450,000) + (2 × 450,000 × 1.5) = 9,450,000 VND`.

All three mitigations are guarded by the regression tests listed above.
