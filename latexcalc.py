from sympy.parsing.latex import parse_latex
from sympy import simplify, pretty
import sys


def main():
    expr = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else input("Expression: ")
    parsed = parse_latex(expr)
    result = simplify(parsed)

    print(f"  expr: {pretty(parsed)}")
    print(f"result: {pretty(result)}")


if __name__ == "__main__":
    main()
