# AI Debug Log

**AI assistant**: Claude

**Prompt used for each file**: "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?" The code and its output or stack trace were included.

## Bug 1 – bug1.py
**Error**: `SyntaxError: expected ':'` (line 7)
**AI Diagnosis**: The `for` statement on line 7 has no colon at the end. Python needs the colon to know that an indented block follows, so the file cannot be parsed and nothing runs.
**Suggested Fix**: Change `for word in text.lower().split()` to `for word in text.lower().split():`.
**Alternative Fixes Tested**: None.
**Result**: Fix works as expected.

## Bug 2 – bug2.js
**Observed Output**: `95 -> D`, `85 -> D`, `72 -> D`, `55 -> D`, `30 -> F`
**AI Diagnosis**: An `if / else if` chain stops at the first true condition. `score >= 50` is checked first, so it catches every passing score and the C, B and A branches can never run.
**Suggested Fix**: Check the highest limit first: 90, 80, 70, then 50.
**Alternative Fixes Tested**: Keep the order and give each branch an upper limit, for example `score >= 50 && score < 70`. It gave the same grade for every whole number from 0 to 100.
**Result**: Both work. The reordered version was kept because it is shorter and has no repeated limits.

## Bug 3 – bug3.py
**Error**: `ZeroDivisionError: division by zero` in `average`, called from `report`
**AI Diagnosis**: Murad has an empty list of grades, so `len(grades)` is 0 and the division fails. The exception also stops the report before Leyla is printed.
**Suggested Fix**: Return `None` from `average` when the list is empty, and print `no grades` for that student.
**Alternative Fixes Tested**: Divide by `(len(grades) or 1)`. The crash disappears, but an empty list gives `0.0`, the same as a student who really scored 0.
**Result**: The `None` version was kept. The alternative was rejected because it hides missing data.

## Bug 4 – bug4.c
**Observed Output**: `[]`
**AI Diagnosis**: When `i` is 0, `src[len - i]` is `src[len]`, which is the terminating `'\0'` and not the last letter. That byte is copied to `dst[0]`, so `printf` sees an empty string. The first letter of `src` is never copied.
**Suggested Fix**: Use `src[len - 1 - i]`, because the last letter is at index `len - 1`.
**Alternative Fixes Tested**: Loop `i` from 1 to `len` and write `dst[i - 1] = src[len - i]`. It gave the same results on all four test strings.
**Result**: Both work. The first was kept because the loop keeps its usual 0-based form.

## Bug 5 – bug5.js
**Observed Output**: `Median: 3` (expected 25)
**AI Diagnosis**: Without a compare function, `sort()` compares values as strings. `"100"` comes before `"25"`, so the order is `100, 25, 3, 40, 9` and the middle value is 3.
**Suggested Fix**: Use a numeric compare function: `sort((a, b) => a - b)`.
**Alternative Fixes Tested**: Drop the copy and sort `numbers` directly. The median is right (25), but the original list becomes `[3, 9, 25, 40, 100]`, which breaks the requirement not to change it.
**Result**: The numeric sort on a copy was kept. The alternative was rejected.

## Bug 6 – bug6.py
**Observed Output**: both posts print `['python', 'javascript']`
**AI Diagnosis**: A default value is created once, when the function is defined. Every call without `tags` therefore appends to the same list.
**Suggested Fix**: Use `tags=None` and create a new list inside the function with `if tags is None`.
**Alternative Fixes Tested**: `tags = tags or []`. It separates the two posts, but an empty list passed by the caller is also replaced, so the caller's list stays `[]` after `add_tag("x", my_list)`.
**Result**: The `is None` version was kept. The alternative was rejected because it only passes the obvious test.
