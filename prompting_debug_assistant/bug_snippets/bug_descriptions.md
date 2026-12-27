# Bug Descriptions

## Bug 1 – bug1.py
**Intended Behavior**: Count how many times each word appears in a text, ignoring case, and print the totals in alphabetical order.
**Issue Type**: Syntax error.
**Notes**: Python refuses to run the file: `SyntaxError: expected ':'` on line 7.

## Bug 2 – bug2.js
**Intended Behavior**: Convert a score into a letter grade: 90+ is A, 80+ is B, 70+ is C, 50+ is D, anything lower is F.
**Issue Type**: Logical error.
**Notes**: No error is shown, but every score of 50 or more gets a D, even 95.

## Bug 3 – bug3.py
**Intended Behavior**: Print the average grade of every student, including students who have no grades yet.
**Issue Type**: Runtime exception.
**Notes**: The program stops with `ZeroDivisionError: division by zero` when a student has an empty list of grades.

## Bug 4 – bug4.c
**Intended Behavior**: Copy a string into another buffer in reverse order, so `Holberton` becomes `notrebloH`.
**Issue Type**: Off-by-one error.
**Notes**: It compiles with no warnings under `-Wall -Wextra`, but prints an empty string: `[]`.

## Bug 5 – bug5.js
**Intended Behavior**: Return the median of a list of numbers without changing the original list.
**Issue Type**: Misuse of a library function.
**Notes**: The median of `[100, 9, 25, 3, 40]` should be 25, but the program prints 3.

## Bug 6 – bug6.py
**Intended Behavior**: Add a tag to a list of tags. If no list is given, start a new one.
**Issue Type**: Misuse of a data type (mutable default argument).
**Notes**: Two separate posts end up sharing the same tags.
