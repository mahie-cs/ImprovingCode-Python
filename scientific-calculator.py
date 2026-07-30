import ast
import math as m
from prompt_toolkit import prompt

RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
BOLD = "\033[1m"
RESET = "\033[0m"

ALLOWED_NAMES = {
    "pi": m.pi,
    "e": m.e,
    "sin": lambda x: m.sin(m.radians(x)),
    "cos": lambda x: m.cos(m.radians(x)),
    "tan": lambda x: m.tan(m.radians(x)),
    "asin": lambda x: m.degrees(m.asin(x)),
    "acos": lambda x: m.degrees(m.acos(x)),
    "atan": lambda x: m.degrees(m.atan(x)),
    "arcsin": lambda x: m.degrees(m.asin(x)),
    "arccos": lambda x: m.degrees(m.acos(x)),
    "arctan": lambda x: m.degrees(m.atan(x)),
    "log": m.log10,
    "ln": m.log,
    "sqrt": m.sqrt,
}


def preprocess_expression(expr: str) -> str:
    expr = expr.replace("sin^-1", "asin")
    expr = expr.replace("cos^-1", "acos")
    expr = expr.replace("tan^-1", "atan")
    expr = expr.replace("^", "**")
    expr = expr.replace("mod", "%")
    return expr


def safe_eval(node):
    if isinstance(node, ast.Expression):
        return safe_eval(node.body)

    elif isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Invalid constant value")

    elif isinstance(node, ast.BinOp):
        left = safe_eval(node.left)
        right = safe_eval(node.right)
        if isinstance(node.op, ast.Add):
            return left + right
        elif isinstance(node.op, ast.Sub):
            return left - right
        elif isinstance(node.op, ast.Mult):
            return left * right
        elif isinstance(node.op, ast.Div):
            if right == 0:
                raise ZeroDivisionError("Division by zero")
            return left / right
        elif isinstance(node.op, ast.Pow):
            return left**right
        elif isinstance(node.op, ast.Mod):
            return left % right
        elif isinstance(node.op, ast.FloorDiv):
            return left // right
        else:
            raise ValueError(f"Unsupported binary operator: {type(node.op).__name__}")

    elif isinstance(node, ast.UnaryOp):
        operand = safe_eval(node.operand)
        if isinstance(node.op, ast.USub):
            return -operand
        elif isinstance(node.op, ast.UAdd):
            return +operand
        else:
            raise ValueError(f"Unsupported unary operator: {type(node.op).__name__}")

    elif isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name):
            raise ValueError("Invalid function call structure")
        func_name = node.func.id
        if func_name not in ALLOWED_NAMES:
            raise ValueError(f"Unknown function: {func_name}")

        args = [safe_eval(arg) for arg in node.args]
        return ALLOWED_NAMES[func_name](*args)

    elif isinstance(node, ast.Name):
        if node.id in ALLOWED_NAMES:
            return ALLOWED_NAMES[node.id]
        raise ValueError(f"Unknown variable or constant: {node.id}")

    else:
        raise ValueError(f"Unsupported syntax: {type(node).__name__}")


def evaluate(expression: str) -> float:
    cleaned_expr = preprocess_expression(expression)
    parsed_ast = ast.parse(cleaned_expr, mode="eval")
    return safe_eval(parsed_ast)


def goodbye():
    print(f"{YELLOW}Goodbye!{RESET}")
    exit()


def print_help():
    print(
        f"""
{BOLD}{CYAN}=== Mathematical Operations & Functions ==={RESET}
  {GREEN}Operators:{RESET}     +  -  *  /  ^ (or **)  mod (or %)
  {GREEN}Brackets:{RESET}      ( )
  {GREEN}Trig (deg):{RESET}    sin(x), cos(x), tan(x)
  {GREEN}Inv Trig:{RESET}      sin^-1(x), cos^-1(x), tan^-1(x) [or asin, acos, atan]
  {GREEN}Logarithms:{RESET}    log(x) [base 10], ln(x) [natural log]
  {GREEN}Constants:{RESET}     pi, e
  {GREEN}Commands:{RESET}      exit, quit
"""
    )


def main():
    print(f"{BOLD}{CYAN}=== Scientific Calculator ==={RESET}")
    print("Type 'help' to view available functions or 'exit' to quit.\n")

    while True:
        try:
            user_input = prompt("> ", placeholder="Enter calculation (e.g., 5 + 3 * (2 ^ 2))")
            cleaned_input = user_input.strip()

            if not cleaned_input:
                continue

            if cleaned_input.lower() in ("exit", "quit"):
                goodbye()

            if cleaned_input.lower() == "help":
                print_help()
                continue

            result = evaluate(cleaned_input)

            if isinstance(result, float):
                if m.isclose(result, round(result), abs_tol=1e-12):
                    result = round(result)

            if isinstance(result, float) and result.is_integer():
                result = int(result)

            print(f"{GREEN}Result: {result}{RESET}\n")

        except ZeroDivisionError as e:
            print(f"{RED}Math Error: {e}{RESET}\n")
        except (ValueError, SyntaxError, TypeError) as e:
            print(f"{RED}Invalid Expression: {e}{RESET}\n")
        except Exception as e:
            print(f"{RED}Error: {e}{RESET}\n")


main()
