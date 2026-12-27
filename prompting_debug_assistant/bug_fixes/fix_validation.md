# Fix Validation

Every result below comes from running the fixed code. The buggy versions were run first to confirm each problem. No changes were needed beyond the AI-suggested fixes; where there were several, testing decided which one was kept.

## Bug 1 – bug1_fixed.py
- **Input**: `"the cat and the dog and the bird"`
- **Expected Output**: the 3, and 2, bird 1, cat 1, dog 1
- **Actual Output**: the 3, and 2, bird 1, cat 1, dog 1 ✅
- **Input**: `""`
- **Expected Output**: `{}`
- **Actual Output**: `{}` ✅
- **Input**: `"Hi hi HI"`
- **Expected Output**: `{'hi': 3}`
- **Actual Output**: `{'hi': 3}` ✅

## Bug 2 – bug2_fixed.js
- **Input**: 95, 85, 72, 55, 30
- **Expected Output**: A, B, C, D, F
- **Actual Output**: A, B, C, D, F ✅
- **Input** (limits): 100, 90, 89, 80, 79, 70, 69, 50, 49, 0
- **Expected Output**: A, A, B, B, C, C, D, D, F, F
- **Actual Output**: A, A, B, B, C, C, D, D, F, F ✅

## Bug 3 – bug3_fixed.py
- **Input**: Aylin `[90, 80, 100]`, Murad `[]`, Leyla `[70, 75]`
- **Expected Output**: Aylin 90.0, Murad no grades, Leyla 72.5
- **Actual Output**: Aylin 90.0, Murad no grades, Leyla 72.5 ✅
- **Input**: `average([0])`
- **Expected Output**: `0.0` (a real zero is not treated as missing)
- **Actual Output**: `0.0` ✅

## Bug 4 – bug4_fixed.c
Compiled with `gcc -Wall -Wextra -Werror -fsanitize=address,undefined`; no warnings or memory errors.
- **Input**: `"Holberton"`
- **Expected Output**: `notrebloH`
- **Actual Output**: `notrebloH` ✅
- **Input**: `"ab"`, `"a"`, `""`
- **Expected Output**: `"ba"`, `"a"`, `""`
- **Actual Output**: `"ba"`, `"a"`, `""` ✅

## Bug 5 – bug5_fixed.js
- **Input**: `[100, 9, 25, 3, 40]`
- **Expected Output**: 25, original list unchanged
- **Actual Output**: 25, original list unchanged ✅
- **Input** (even length): `[10, 9, 8, 100]`
- **Expected Output**: 9.5
- **Actual Output**: 9.5 ✅
- **Input**: `[7]` and `[-1, -10, 5]`
- **Expected Output**: 7 and -1
- **Actual Output**: 7 and -1 ✅

## Bug 6 – bug6_fixed.py
- **Input**: `add_tag("python")`, then `add_tag("javascript")`
- **Expected Output**: `['python']`, then `['javascript']`
- **Actual Output**: `['python']`, then `['javascript']` ✅
- **Input**: `add_tag("c", ["a", "b"])`
- **Expected Output**: `['a', 'b', 'c']`
- **Actual Output**: `['a', 'b', 'c']` ✅
- **Input**: the caller passes its own empty list, `my_list = []`
- **Expected Output**: `my_list` becomes `['x']`
- **Actual Output**: `['x']` ✅
