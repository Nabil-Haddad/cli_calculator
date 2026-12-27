# Command-line interface for the calculator.

import argparse
import sys

from cli_calculator.arithmetic import (
    add_two_integers,
    div_two_integers,
    mul_two_integers,
    sub_two_integers,
)

# name -> (function, symbol, help text)
OPERATIONS = {
    "sum": (add_two_integers, "+", "add two integers"),
    "sub": (sub_two_integers, "-", "subtract the second integer from the first"),
    "mul": (mul_two_integers, "*", "multiply two integers"),
    "div": (div_two_integers, "/", "divide the first integer by the second"),
}


def format_number(value):
    # Show whole-number results without a trailing '.0'.
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="cli_calculator",
        description="A simple command-line calculator for two integers.",
    )
    subparsers = parser.add_subparsers(
        title="commands", dest="command", required=True, metavar="<command>"
    )

    for name, (func, symbol, help_text) in OPERATIONS.items():
        subparser = subparsers.add_parser(
            name, help=help_text, description=help_text.capitalize() + "."
        )
        subparser.add_argument("first_number", type=int, help="the first integer")
        subparser.add_argument("second_number", type=int, help="the second integer")
        subparser.set_defaults(func=func, symbol=symbol)

    return parser


def cli(argv=None):
    args = build_parser().parse_args(argv)

    try:
        result = args.func(args.first_number, args.second_number)
    except ZeroDivisionError:
        print("Error: cannot divide by zero.", file=sys.stderr)
        return 1

    print(
        f"{args.first_number} {args.symbol} {args.second_number} "
        f"= {format_number(result)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(cli())
