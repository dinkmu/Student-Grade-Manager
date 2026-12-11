"""
display.py
----------
Terminal formatting utilities for displaying student results and statistics.
"""

from grading import StudentRecord, calculate_statistics, get_grade


def format_results_table(students: list[StudentRecord]) -> str:
    """
    Builds a formatted table of students, grades, and class statistics.
    Returns a friendly message if there are no records.
    """
    if not students:
        return "\n📂 No student records found yet. Add some students first!"

    stats = calculate_statistics(students)
    name_width = max(12, max(len(s["name"]) for s in students) + 2)
    divider = "—" * (name_width + 13)

    lines = ["", divider, f"{'Name':<{name_width}} {'Mark':<6} {'Grade':<5}"]

    for student in students:
        grade = get_grade(student["mark"])
        lines.append(f"{student['name']:<{name_width}} {student['mark']:<6} {grade:<5}")

    lines.append(divider)
    if stats is not None:
        lines.append(
            f"Average: {stats['average']:.1f}    "
            f"Highest: {stats['highest']}    "
            f"Lowest: {stats['lowest']}"
        )
        lines.append(divider)

    return "\n".join(lines)