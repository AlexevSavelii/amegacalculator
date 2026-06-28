import pytest

from engineering_calculator import Calculator, CalculatorError


def test_basic_operations():
    calculator = Calculator()

    assert calculator.evaluate("2 + 2") == 4
    assert calculator.evaluate("10 - 3") == 7
    assert calculator.evaluate("4 * 5") == 20
    assert calculator.evaluate("10 / 2") == 5
    assert calculator.evaluate("10 // 3") == 3
    assert calculator.evaluate("10 % 3") == 1


def test_parentheses_and_power():
    calculator = Calculator()

    assert calculator.evaluate("(2 + 3) * 4") == 20
    assert calculator.evaluate("2 ** 10") == 1024


def test_math_functions():
    calculator = Calculator()

    assert calculator.evaluate("sqrt(81)") == 9
    assert calculator.evaluate("cbrt(27)") == 3
    assert calculator.evaluate("log(8, 2)") == 3
    assert calculator.evaluate("log10(1000)") == 3
    assert calculator.evaluate("factorial(5)") == 120


def test_constants():
    calculator = Calculator()

    assert calculator.evaluate("round(pi, 2)") == 3.14
    assert calculator.evaluate("sin(pi / 2)") == 1


def test_division_by_zero():
    calculator = Calculator()

    with pytest.raises(CalculatorError):
        calculator.evaluate("10 / 0")


def test_unknown_name_is_blocked():
    calculator = Calculator()

    with pytest.raises(CalculatorError):
        calculator.evaluate("unknown_value + 2")


def test_dangerous_code_is_blocked():
    calculator = Calculator()

    with pytest.raises(CalculatorError):
        calculator.evaluate("__import__('os').system('echo hacked')")


def test_lists_are_blocked():
    calculator = Calculator()

    with pytest.raises(CalculatorError):
        calculator.evaluate("[1, 2, 3]")
