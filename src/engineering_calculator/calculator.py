import ast
import math
import operator
from dataclasses import dataclass
from typing import Any, Callable


class CalculatorError(Exception):
    """Raised when the expression cannot be safely calculated."""


def _cbrt(value: float) -> float:
    """Return the cube root. Works correctly with negative values."""
    if value < 0:
        return -((-value) ** (1 / 3))
    return value ** (1 / 3)


def _factorial(value: float) -> int:
    """Safe factorial wrapper with validation."""
    if not isinstance(value, int):
        if isinstance(value, float) and value.is_integer():
            value = int(value)
        else:
            raise CalculatorError("factorial() accepts only integer values")

    if value < 0:
        raise CalculatorError("factorial() does not accept negative values")

    if value > 10000:
        raise CalculatorError("factorial() value is too large")

    return math.factorial(value)


def _normalize_number(value: Any) -> Any:
    """Make output cleaner for values like 9.0 or 1.224646799e-16."""
    if isinstance(value, float):
        if abs(value) < 1e-12:
            return 0
        if value.is_integer():
            return int(value)
    return value


@dataclass
class Calculator:
    """Safe engineering calculator.

    It supports arithmetic operations, selected math functions and constants.
    It does not use eval() for user input.
    """

    max_power: int = 1000

    def __post_init__(self) -> None:
        self.binary_operations: dict[type[ast.operator], Callable[[Any, Any], Any]] = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.FloorDiv: operator.floordiv,
            ast.Mod: operator.mod,
            ast.Pow: self._safe_power,
        }

        self.unary_operations: dict[type[ast.unaryop], Callable[[Any], Any]] = {
            ast.UAdd: operator.pos,
            ast.USub: operator.neg,
        }

        self.functions: dict[str, Callable[..., Any]] = {
            "sqrt": math.sqrt,
            "cbrt": _cbrt,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "asin": math.asin,
            "acos": math.acos,
            "atan": math.atan,
            "radians": math.radians,
            "degrees": math.degrees,
            "log": math.log,
            "ln": math.log,
            "log10": math.log10,
            "exp": math.exp,
            "floor": math.floor,
            "ceil": math.ceil,
            "abs": abs,
            "round": round,
            "pow": self._safe_power,
            "factorial": _factorial,
        }

        self.constants: dict[str, float] = {
            "pi": math.pi,
            "e": math.e,
            "tau": math.tau,
        }

    def evaluate(self, expression: str) -> Any:
        """Calculate a mathematical expression and return its result."""
        expression = expression.strip()

        if not expression:
            raise CalculatorError("empty expression")

        try:
            tree = ast.parse(expression, mode="eval")
        except SyntaxError as error:
            raise CalculatorError("invalid expression syntax") from error

        result = self._eval_node(tree.body)
        return _normalize_number(result)

    def _eval_node(self, node: ast.AST) -> Any:
        if isinstance(node, ast.Constant):
            return self._eval_constant(node)

        if isinstance(node, ast.BinOp):
            return self._eval_binary_operation(node)

        if isinstance(node, ast.UnaryOp):
            return self._eval_unary_operation(node)

        if isinstance(node, ast.Name):
            return self._eval_name(node)

        if isinstance(node, ast.Call):
            return self._eval_call(node)

        raise CalculatorError(f"unsupported expression element: {type(node).__name__}")

    def _eval_constant(self, node: ast.Constant) -> int | float:
        if isinstance(node.value, bool):
            raise CalculatorError("boolean values are not supported")

        if isinstance(node.value, (int, float)):
            return node.value

        raise CalculatorError("only numbers are supported")

    def _eval_binary_operation(self, node: ast.BinOp) -> Any:
        operation_type = type(node.op)

        if operation_type not in self.binary_operations:
            raise CalculatorError("unsupported binary operation")

        left = self._eval_node(node.left)
        right = self._eval_node(node.right)

        try:
            return self.binary_operations[operation_type](left, right)
        except ZeroDivisionError as error:
            raise CalculatorError("division by zero") from error
        except ValueError as error:
            raise CalculatorError(str(error)) from error
        except OverflowError as error:
            raise CalculatorError("result is too large") from error

    def _eval_unary_operation(self, node: ast.UnaryOp) -> Any:
        operation_type = type(node.op)

        if operation_type not in self.unary_operations:
            raise CalculatorError("unsupported unary operation")

        operand = self._eval_node(node.operand)
        return self.unary_operations[operation_type](operand)

    def _eval_name(self, node: ast.Name) -> float:
        if node.id in self.constants:
            return self.constants[node.id]

        raise CalculatorError(f"unknown name: {node.id}")

    def _eval_call(self, node: ast.Call) -> Any:
        if not isinstance(node.func, ast.Name):
            raise CalculatorError("only direct function calls are supported")

        function_name = node.func.id

        if function_name not in self.functions:
            raise CalculatorError(f"unknown function: {function_name}")

        if node.keywords:
            raise CalculatorError("keyword arguments are not supported")

        arguments = [self._eval_node(argument) for argument in node.args]

        try:
            return self.functions[function_name](*arguments)
        except CalculatorError:
            raise
        except TypeError as error:
            raise CalculatorError(f"wrong arguments for {function_name}()") from error
        except ValueError as error:
            raise CalculatorError(str(error)) from error
        except OverflowError as error:
            raise CalculatorError("result is too large") from error

    def _safe_power(self, left: Any, right: Any) -> Any:
        if abs(right) > self.max_power:
            raise CalculatorError(f"power is too large. Maximum allowed power is {self.max_power}")

        return operator.pow(left, right)
