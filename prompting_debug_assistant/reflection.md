# Reflection on AI-Assisted Debugging

## Introduction
This project used an AI assistant, Claude, to debug six short programs in Python, JavaScript and C. Each one contained a single deliberate bug: a syntax error, a logic error, a runtime exception, an off-by-one error, a misused library function and a mutable default argument. The assistant received the code with its output or stack trace, explained the problem and suggested a fix. Every fix was then run against normal and edge-case inputs.

## AI Strengths
The easiest bugs were the ones with an error message. For `bug1.py`, the message `expected ':'` already named the problem. The traceback in `bug3.py` led directly to the division by zero.

The assistant also did well on silent bugs with well-known patterns. It recognized that `sort()` compares numbers as strings, and that `tags=[]` is created only once. The explanations were as useful as the fixes, because they showed why the output was wrong. In `bug5.js`, for example, the string order `100, 25, 3, 40, 9` explains exactly why the median came out as 3.

## AI Weaknesses
The hardest part was not finding a bug but choosing the right fix. Three alternative fixes solved the visible problem and still behaved badly:

- `len(grades) or 1` stopped the crash, but reported missing grades as `0.0`.
- Sorting the original list gave the right median, but changed the caller's data.
- `tags = tags or []` separated the two posts, but ignored an empty list passed by the caller.

Each of these looks correct when only the original example is tested. The programs were also short, and their intended behavior was written down. In a large codebase with unclear requirements, the assistant would have much less to rely on.

## Human Role
A person has to decide what "correct" means. Nothing in `bug3.py` says whether a student without grades should show `0.0`, `no grades` or nothing at all. That depends on who reads the report. The same is true for the list in `bug5.js`: the fix is only wrong because the description says the original must not change.

Trust should therefore depend on evidence. A syntax fix can be accepted after one run. A change in logic needs tests at the limits, with empty input and with repeated calls.

## Conclusion
AI gave a diagnosis for each bug quickly, while validation still took careful work. The most useful workflow was simple: reproduce the bug, give the assistant the real output, ask for a reason and not only a patch, compare more than one fix, and test edge cases. In real projects, AI is best treated as a quick first reviewer. Its answer is a hypothesis, and the tests and the developer decide whether it is right.
