"""Completed batch calculation module for the SCCM4910 coursework.

Uses the four arithmetic functions from the existing lab calculator.py.
"""

from calculator import add, subtract, multiply, divide

OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
}


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    """
    op = str(operation).strip()
    if op not in OPERATIONS:
        return ("ERROR", "", "UNKNOWN_OPERATION")

    a_clean = str(a_text).strip()
    b_clean = str(b_text).strip()
    if not a_clean or not b_clean:
        return ("ERROR", "", "INVALID_NUMBER")

    try:
        a = float(a_clean)
        b = float(b_clean)
    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")

    if op == "divide" and b == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")

    result = OPERATIONS[op](a, b)
    return ("OK", result, "")
