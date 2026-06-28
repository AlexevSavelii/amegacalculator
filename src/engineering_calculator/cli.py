from __future__ import annotations

from .calculator import Calculator, CalculatorError


HELP_TEXT = """
Available operations:
  +    addition
  -    subtraction
  *    multiplication
  /    division
  //   floor division
  %    remainder
  **   power

Examples:
  2 + 2 * 5
  (2 + 3) * 4
  sqrt(81)
  cbrt(27)
  2 ** 10
  sin(pi / 2)
  tan(radians(45))
  log(8, 2)
  log10(1000)
  factorial(5)

Constants:
  pi, e, tau

Commands:
  help      show this help message
  history   show calculation history
  clear     clear calculation history
  exit      close calculator
"""


def print_header() -> None:
    print("=" * 42)
    print("Engineering Calculator")
    print("Type 'help' to see examples.")
    print("Type 'exit' to quit.")
    print("=" * 42)


def run_cli() -> None:
    calculator = Calculator()
    history: list[str] = []

    print_header()

    while True:
        expression = input("\n> ").strip()

        if expression.lower() in {"exit", "quit"}:
            print("Calculator closed.")
            break

        if expression.lower() == "help":
            print(HELP_TEXT)
            continue

        if expression.lower() == "history":
            if not history:
                print("History is empty.")
            else:
                for index, item in enumerate(history, start=1):
                    print(f"{index}. {item}")
            continue

        if expression.lower() == "clear":
            history.clear()
            print("History cleared.")
            continue

        try:
            result = calculator.evaluate(expression)
        except CalculatorError as error:
            print(f"Error: {error}")
            continue

        output = f"{expression} = {result}"
        history.append(output)
        print(result)
