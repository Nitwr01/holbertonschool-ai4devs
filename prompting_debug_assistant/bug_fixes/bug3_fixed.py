#!/usr/bin/python3
"""Print the average grade of every student."""


def average(grades):
    if not grades:
        return None
    return sum(grades) / len(grades)


def report(students):
    lines = []
    for student in students:
        result = average(student["grades"])
        if result is None:
            lines.append("{}: no grades".format(student["name"]))
        else:
            lines.append("{}: {:.1f}".format(student["name"], result))
    return lines


if __name__ == "__main__":
    students = [
        {"name": "Aylin", "grades": [90, 80, 100]},
        {"name": "Murad", "grades": []},
        {"name": "Leyla", "grades": [70, 75]},
    ]
    for line in report(students):
        print(line)
