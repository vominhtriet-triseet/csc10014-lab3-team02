# BUG-7: Fee question with the number written as a word gives a wrong total

**Severity:** major
**Where:** API

## Steps to reproduce
1. Open CMD in the project directory.
2. Run: python -c "from tools import parse_credits; print(parse_credits('tuition for 18 credits and two retakes'))"

## Expected
(18, 2)

## Actual (paste the exact output or error)
(18, 0)

## Evidence
Reproduced using the CMD command above.
Function: parse_credits() in tools.py.

## Cause (after investigation)
The function uses \d+ to extract numeric digits. It does not recognize number words such as "two", so the retake count defaults to 0.

## Fix (commit / PR link) and regression test name
Pending implementation.
