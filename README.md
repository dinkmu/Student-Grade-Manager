# Student Grade Manager

A lightweight, modular, terminal-based Python application designed to collect student marks, calculate letter grades using inclusive scoring boundaries, and display class statistics.

Built with separated modules, explicit error handling (including validation exceptions and Windows terminal interrupts), and strict input validation so invalid input or keyboard interrupts never crash the program.

## Features

- **Modular Architecture**:
  - `grade_manager.py`: Interactive menu loop, user prompts, and `KeyboardInterrupt` / `EOFError` handling.
  - `grading.py`: Input validation, custom exceptions (`InvalidNameError`, `InvalidMarkError`), inclusive letter grade calculation, and summary statistics.
  - `display.py`: Terminal table and statistics formatting.
- **Inclusive Grading Scale**:
  - `90 - 100`: **A**
  - `80 - 89`: **B**
  - `70 - 79`: **C**
  - `60 - 69`: **D**
  - `Below 60`: **E**
- **Strict Input Validation & Error Handling**:
  - **Names**: Rejects empty input, numbers, and special characters (`@`, `#`, `!`, etc.); allows only letters and spaces.
  - **Marks**: Rejects non-numeric text (`abc`), `NaN`/infinite values, negative numbers (`-5`), and marks above `100`; converts whole numbers (such as `90.0`) to integers for clean output.
  - **Terminal Interrupts**: Handles `Ctrl+C` (`KeyboardInterrupt`) and `Ctrl+Z` + `Enter` (`EOFError`) cleanly on Windows.
- **Duplicate Name Support**: Uses a list of student record dictionaries so students with identical names stay distinct.
- **Formatted Results & Statistics**: Displays an aligned table with each student's mark and letter grade plus **Average**, **Highest**, and **Lowest** marks.

## Project Structure

```text
student_grade_manager/
├── grade_manager.py      # Entry point and interactive menu loop
├── grading.py            # Validation, custom errors, grading rules, and statistics
├── display.py            # Terminal table and summary formatting
├── .gitignore            # Git ignore file for Python cache and Windows/IDE artifacts
└── README.md             # Project documentation