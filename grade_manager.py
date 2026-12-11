"""
grade_manager.py
----------------
Entry point for the terminal-based Student Grade Manager.
"""

from display import format_results_table
from grading import (
    InvalidMarkError,
    InvalidNameError,
    StudentRecord,
    create_student_record,
    parse_mark,
    validate_name,
)


def prompt_for_name(input_func=input) -> str:
    """Prompts until a valid student name is entered."""
    while True:
        raw_name = input_func("Enter student name: ")
        try:
            return validate_name(raw_name)
        except InvalidNameError as exc:
            print(f"⚠️ Error: {exc} Try again.")


def prompt_for_mark(input_func=input) -> int | float:
    """Prompts until a valid mark (0-100) is entered."""
    while True:
        raw_mark = input_func("Enter student mark (0-100): ")
        try:
            return parse_mark(raw_mark)
        except InvalidMarkError as exc:
            print(f"⚠️ Error: {exc} Please try again.")


def add_student(students: list[StudentRecord], input_func=input) -> StudentRecord:
    """Collects one valid student record and appends it to `students`."""
    print("\n--- Add New Student ---")
    name = prompt_for_name(input_func=input_func)
    mark = prompt_for_mark(input_func=input_func)

    record = create_student_record(name, mark)
    students.append(record)
    print(f"✅ Success: Added '{record['name']}' with mark {record['mark']}.")
    return record


def show_results(students: list[StudentRecord]) -> None:
    """Prints the formatted grade table and statistics."""
    print(format_results_table(students))


def print_menu() -> None:
    """Displays the main navigation menu."""
    print("\n=== Student Grade Manager ===")
    print("1. Add Student")
    print("2. Show Results")
    print("3. Quit")


def run_menu(students: list[StudentRecord] | None = None, input_func=input) -> None:
    """Runs the main interactive menu loop."""
    if students is None:
        students = []

    while True:
        print_menu()
        try:
            choice = input_func("Select an option (1-3): ").strip()
        except EOFError:
            print("\n👋 Input stream closed. Exiting Grade Manager.")
            break

        if choice == "1":
            add_student(students, input_func=input_func)
        elif choice == "2":
            show_results(students)
        elif choice == "3":
            print("\n👋 Exiting Grade Manager. Have a great day!")
            break
        else:
            print("\n⚠️ [Invalid Input] Please enter 1, 2, or 3.")


def main() -> None:
    """Application entry point with top-level interrupt handling."""
    try:
        run_menu()
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted by user (Ctrl+C). Exiting Grade Manager.")


if __name__ == "__main__":
    main()