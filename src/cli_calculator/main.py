# Entry point: run with `python -m cli_calculator.main <command> <a> <b>`.

import sys

from cli_calculator.cli import cli


if __name__ == "__main__":
    sys.exit(cli())
