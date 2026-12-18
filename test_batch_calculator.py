import pytest
from batch_calculator import process_calculation


def test_process_add_missing():
    assert process_calculation("add", "4", "6") == ("OK", 10, "")


def test_process_subtract():
    assert process_calculation("subtract", "15", "9") == ("OK", 6, "")


def test_process_multiply():
    assert process_calculation("multiply", "7", "8") == ("OK", 56, "")


def test_process_divide():
    assert process_calculation("divide", "18", "4") == ("OK", 4.5, "")


def test_process_negatives_and_decimals():
    status, result, err = process_calculation("add", "-2.5", "1.25")
    assert status == "OK"
    assert result == pytest.approx(-1.25)
    assert err == ""

    status, result, err = process_calculation("multiply", "-3", "0.5")
    assert status == "OK"
    assert result == pytest.approx(-1.5)
    assert err == ""


def test_process_whitespace_trimmed():
    assert process_calculation("  add ", " 12 ", "\t8 ") == ("OK", 20, "")


def test_process_zero_operand():
    assert process_calculation("multiply", "0", "9.5") == ("OK", 0, "")
    assert process_calculation("divide", "0", "5") == ("OK", 0, "")


def test_error_unknown_operation():
    assert process_calculation("power", "2", "3") == ("ERROR", "", "UNKNOWN_OPERATION")
    # Case-sensitive check
    assert process_calculation("ADD", "2", "3") == ("ERROR", "", "UNKNOWN_OPERATION")


def test_error_invalid_number():
    assert process_calculation("add", "", "5") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("add", "abc", "5") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("subtract", "4", "xyz") == ("ERROR", "", "INVALID_NUMBER")


def test_error_division_by_zero():
    assert process_calculation("divide", "9", "0") == ("ERROR", "", "DIVISION_BY_ZERO")
    assert process_calculation("divide", "9", "0.0") == ("ERROR", "", "DIVISION_BY_ZERO")


def test_error_priority():
    # UNKNOWN_OPERATION takes priority over INVALID_NUMBER and DIVISION_BY_ZERO
    assert process_calculation("mod", "abc", "0") == ("ERROR", "", "UNKNOWN_OPERATION")
    # INVALID_NUMBER takes priority over DIVISION_BY_ZERO
    assert process_calculation("divide", "abc", "0") == ("ERROR", "", "INVALID_NUMBER")
