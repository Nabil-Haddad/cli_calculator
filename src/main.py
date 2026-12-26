# Entry point: run with `python -m src.main <command> <a> <b>`.

import sys

from src.cli import cli


if __name__ == "__main__":
    sys.exit(cli())
