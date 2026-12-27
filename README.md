# cli-calculator

A small command-line calculator for two integers: add, subtract, multiply and divide.

## Installation

```bash
pip install cli-calculator
```

Requires Python 3.9 or newer. There are no other dependencies.

## Usage

```bash
cli_calculator <command> <first_number> <second_number>
```

| Command | Operation      | Example                  | Output          |
|---------|----------------|--------------------------|-----------------|
| `sum`   | addition       | `cli_calculator sum 2 3` | `2 + 3 = 5`     |
| `sub`   | subtraction    | `cli_calculator sub 2 5` | `2 - 5 = -3`    |
| `mul`   | multiplication | `cli_calculator mul 4 -3`| `4 * -3 = -12`  |
| `div`   | division       | `cli_calculator div 10 4`| `10 / 4 = 2.5`  |

Whole-number results are printed without a trailing `.0`.

Run `cli_calculator --help`, or `cli_calculator <command> --help`, for details.

### Errors

Dividing by zero prints an error to stderr and exits with status `1`:

```console
$ cli_calculator div 5 0
Error: cannot divide by zero.
```

Arguments that are not integers are rejected with a usage message and exit status `2`.

You can also run the package as a module:

```bash
python -m cli_calculator.main sum 2 3
```

## Development

```bash
git clone https://github.com/Nabil-Haddad/cli_calculator.git
cd cli_calculator
pip install -e . pytest
pytest
```

To build the distribution files:

```bash
pip install build
python -m build
```

## License

Released under the [MIT License](LICENSE).
