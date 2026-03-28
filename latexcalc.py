from sympy.parsing.latex import parse_latex
from sympy import simplify, pretty
import sys


def evaluate(expr):
    try:
        parsed = parse_latex(expr)
        result = simplify(parsed)
        print(f"  expr: {pretty(parsed)}")
        print(f"result: {pretty(result)}")
    except Exception as e:
        print(f"error: {e}")


def main():
    # Single expression mode
    if len(sys.argv) > 1:
        evaluate(" ".join(sys.argv[1:]))
        return

    # REPL mode
    print("latexcalc — type an expression, or 'q' to quit\n")
    while True:
        try:
            expr = input("› ")
            if expr.strip().lower() in ("q", "quit", "exit"):
                break
            if expr.strip():
                evaluate(expr)
                print()
        except (KeyboardInterrupt, EOFError):
            break


if __name__ == "__main__":
    main()
