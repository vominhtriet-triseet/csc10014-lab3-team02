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
