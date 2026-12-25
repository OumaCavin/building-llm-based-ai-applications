"""One calculator, shared by every tool call in the course.

Tool arguments come from a model, which means they are untrusted input.
Nothing here evaluates code: an expression is parsed with the abstract
syntax tree and only numbers and arithmetic operators are allowed.

The calculator is deliberately forgiving. It pulls the expression out of a
whole question, and it reports a failure as text instead of raising,
because a tool that raises takes the agent loop down with it.
"""

from __future__ import annotations

import ast
import operator
import re
from typing import Union

#: The arithmetic operators the calculator is allowed to use.
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

#: An arithmetic expression inside a longer piece of text.
EXPRESSION_PATTERN = re.compile(
    r"-?\d+(?:\.\d+)?\s*(?:[-+*/]\s*-?\d+(?:\.\d+)?)+"
)

#: The largest exponent the calculator will evaluate.
MAX_EXPONENT = 100


def extract_arithmetic(text: str) -> str:
    """Return the arithmetic expression inside the text.

    An empty string means there was no expression to find.
    """
    match = EXPRESSION_PATTERN.search(str(text or ""))
    return match.group(0).strip() if match else ""


def evaluate_arithmetic(expression: str) -> Union[int, float]:
    """Evaluate an arithmetic expression.

    Only numbers and arithmetic operators are allowed, so the expression
    can never reach anything but arithmetic. A ValueError is raised for
    anything else, including a call to a Python function.
    """
    tree = ast.parse(str(expression).strip(), mode="eval")

    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
            left = walk(node.left)
            right = walk(node.right)
            if isinstance(node.op, ast.Pow) and (
                abs(right) > MAX_EXPONENT or abs(left) > MAX_EXPONENT
            ):
                raise ValueError("Exponents are limited to %d." % MAX_EXPONENT)
            return OPERATORS[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
            return OPERATORS[type(node.op)](walk(node.operand))
        raise ValueError("Only arithmetic on numbers is allowed.")

    return walk(tree)


def calculate(expression: str) -> str:
    """Calculate an arithmetic expression and always return text.

    The argument may be a whole question, so the expression is pulled out
    of it first. A failure is reported as text rather than raised, because
    a tool that raises takes the whole agent loop down with it.
    """
    candidate = extract_arithmetic(expression) or str(expression or "").strip()
    if not candidate:
        return "The calculator needs an arithmetic expression."
    try:
        return str(evaluate_arithmetic(candidate))
    except SyntaxError:
        return (
            "The calculator could not evaluate %r: it is not an arithmetic expression."
            % candidate
        )
    except (ValueError, TypeError, ZeroDivisionError) as error:
        return "The calculator could not evaluate %r: %s" % (candidate, error)
