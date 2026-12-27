import pytest

from cli_calculator.cli import cli


@pytest.mark.parametrize('argv, expected', [
    (['sum', '2', '3'], '2 + 3 = 5'),
    (['sub', '2', '3'], '2 - 3 = -1'),
    (['mul', '4', '-3'], '4 * -3 = -12'),
    (['div', '10', '2'], '10 / 2 = 5'),
    (['div', '7', '2'], '7 / 2 = 3.5'),
])
def test_operations_print_result(argv, expected, capsys):
    assert cli(argv) == 0
    assert capsys.readouterr().out.strip() == expected


def test_division_by_zero_reports_error(capsys):
    assert cli(['div', '5', '0']) == 1
    captured = capsys.readouterr()
    assert captured.out == ''
    assert 'cannot divide by zero' in captured.err


def test_non_integer_input_is_rejected(capsys):
    with pytest.raises(SystemExit) as exc:
        cli(['sum', '2', 'x'])
    assert exc.value.code == 2
    assert 'invalid int value' in capsys.readouterr().err


def test_command_is_required():
    with pytest.raises(SystemExit):
        cli([])
