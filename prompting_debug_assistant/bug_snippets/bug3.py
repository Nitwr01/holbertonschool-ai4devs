#!/usr/bin/python3
"""Print the average grade of every student."""


def average(grades):
    return sum(grades) / len(grades)


def report(students):
    lines = []
    for student in students:
        lines.append("{}: {:.1f}".format(
            student["name"], average(student["grades"])))
    return lines


if __name__ == "__main__":
    students = [
        {"name": "Aylin", "grades": [90, 80, 100]},
        {"name": "Murad", "grades": []},
        {"name": "Leyla", "grades": [70, 75]},
    ]
    for line in report(students):
        print(line)
