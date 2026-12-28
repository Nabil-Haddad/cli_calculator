# calculate-cli

[![CI](https://github.com/Nabil-Haddad/cli_calculator/actions/workflows/ci.yaml/badge.svg)](https://github.com/Nabil-Haddad/cli_calculator/actions/workflows/ci.yaml)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![PyPI](https://img.shields.io/pypi/v/calculate-cli)](https://pypi.org/project/calculate-cli/)

A small, dependency-free command-line calculator for adding, subtracting, multiplying and dividing two integers.

```console
$ calculate sum 2 3
2 + 3 = 5
$ calculate div 10 4
10 / 4 = 2.5
```

## Features

- Four operations: addition, subtraction, multiplication and division
- Clear, readable output such as `10 / 4 = 2.5`
- Friendly error messages and meaningful exit codes, so it works well in scripts
- Pure Python with no runtime dependencies
- Tested on Linux and Windows with Python 3.10 to 3.13

## Installation

```bash
pip install calculate-cli
```

To install it as an isolated command-line tool, use [pipx](https://pipx.pypa.io):

```bash
pipx install calculate-cli
```

Requires Python 3.10 or newer.

## Usage

```text
calculate <command> <first_number> <second_number>
```

| Command | Operation      | Example              | Output         |
|---------|----------------|----------------------|----------------|
| `sum`   | Addition       | `calculate sum 2 3`  | `2 + 3 = 5`    |
| `sub`   | Subtraction    | `calculate sub 2 5`  | `2 - 5 = -3`   |
| `mul`   | Multiplication | `calculate mul 4 -3` | `4 * -3 = -12` |
| `div`   | Division       | `calculate div 10 4` | `10 / 4 = 2.5` |

Both arguments must be integers, and negative numbers are accepted. Whole-number results are printed without a trailing `.0`, so `calculate div 10 5` prints `10 / 5 = 2`.

For details on any command, run:

```bash
calculate --help
calculate <command> --help
```

You can also run the package as a module:

```bash
python -m calculate_cli.main sum 2 3
```

### Exit codes

| Code | Meaning                                                                  |
|------|--------------------------------------------------------------------------|
| `0`  | Success                                                                  |
| `1`  | Division by zero. The error is written to stderr, nothing goes to stdout |
| `2`  | Invalid usage, such as a missing command or a non-integer argument       |

```console
$ calculate div 5 0
Error: cannot divide by zero.
$ echo $?
1
```

## Development

Clone the repository and install it in editable mode with the test dependencies:

```bash
git clone https://github.com/Nabil-Haddad/cli_calculator.git
cd cli_calculator
pip install -e ".[test]"
```

Run the tests:

```bash
pytest
```

Build the source distribution and wheel:

```bash
pip install build
python -m build
```

### Project layout

```text
src/calculate_cli/
├── arithmetic.py   # the four operations
├── cli.py          # argument parsing and output formatting
└── main.py         # `python -m calculate_cli.main` entry point
test/               # pytest test suite
```

Every pull request and every push to `main` runs the test suite on Ubuntu and Windows across Python 3.10 to 3.13 using GitHub Actions.

## License

Released under the [MIT License](LICENSE).
