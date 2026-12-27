# Entry point: run with `python -m calculate_cli.main <command> <a> <b>`.

import sys

from calculate_cli.cli import cli


if __name__ == "__main__":
    sys.exit(cli())
