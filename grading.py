"""
grading.py
----------
Core grading boundaries, input validation, record creation,
and class statistics calculations.
"""

from typing import TypedDict


class StudentRecord(TypedDict):
    name: str
    mark: int | float


class InvalidNameError(ValueError):
    """Raised when a student name fails validation."""


class InvalidMarkError(ValueError):
    """Raised when a student mark is not a valid number in 0..100."""


def validate_name(raw_name: str) -> str:
    """
    Validates that a student name is non-empty and contains only
    alphabetic letters and spaces. Returns the trimmed name.
    """
    if not isinstance(raw_name, str):
        raise InvalidNameError("Name must be text.")

    name = raw_name.strip()
    if not name:
        raise InvalidNameError("Name cannot be empty.")

    if not all(char.isalpha() or char.isspace() for char in name):
        raise InvalidNameError(
            "Name can only contain letters and spaces (no numbers or special characters)."
        )

    return name


def parse_mark(raw_mark: str) -> int | float:
    """
    Parses and validates a mark string within the inclusive range 0 to 100.
    Converts whole numbers (e.g., 90.0) to int for cleaner display.
    """
    if not isinstance(raw_mark, str):
        raise InvalidMarkError("Mark input must be text.")

    cleaned = raw_mark.strip()
    if not cleaned:
        raise InvalidMarkError("Mark cannot be empty.")

    try:
        mark = float(cleaned)
    except ValueError as exc:
        raise InvalidMarkError(f"'{cleaned}' is not a valid number.") from exc

    # Reject NaN or infinities if ever passed
    if mark != mark or mark in (float("inf"), float("-inf")):
        raise InvalidMarkError(f"'{cleaned}' is not a finite number.")

    if not (0.0 <= mark <= 100.0):
        raise InvalidMarkError(f"{mark} is out of range. Marks must be between 0 and 100.")

    if mark.is_integer():
        return int(mark)
    return mark


def get_grade(mark: int | float) -> str:
    """
    Returns the letter grade for a mark using inclusive boundaries:
    A: 90-100, B: 80-89, C: 70-79, D: 60-69, E: below 60.
    """
    if 90 <= mark <= 100:
        return "A"
    if 80 <= mark <= 89:
        return "B"
    if 70 <= mark <= 79:
        return "C"
    if 60 <= mark <= 69:
        return "D"
    return "E"


def create_student_record(name: str, mark: int | float) -> StudentRecord:
    """Builds a validated student dictionary record."""
    valid_name = validate_name(name)
    valid_mark = parse_mark(str(mark)) if not isinstance(mark, (int, float)) else mark
    if not isinstance(valid_mark, (int, float)) or not (0 <= valid_mark <= 100):
        raise InvalidMarkError("Mark must be a number between 0 and 100.")
    return {"name": valid_name, "mark": valid_mark}


def calculate_statistics(students: list[StudentRecord]) -> dict[str, int | float] | None:
    """
    Computes average, highest, and lowest marks for a non-empty student list.
    Returns None if the list is empty.
    """
    if not students:
        return None

    marks = [student["mark"] for student in students]
    average = round(sum(marks) / len(marks), 1)
    highest = max(marks)
    lowest = min(marks)

    return {
        "average": average,
        "highest": highest,
        "lowest": lowest,
    }