import pytest

from incidentdesk import __version__
from incidentdesk.cli import build_parser, main


def test_version_prints_package_version_and_exits(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])

    assert exc.value.code == 0
    captured = capsys.readouterr()
    assert captured.out == f"incidentdesk {__version__}\n"
    assert captured.err == ""


def test_subcommand_is_still_required(capsys):
    with pytest.raises(SystemExit) as exc:
        main([])

    assert exc.value.code == 2
    assert "required: command" in capsys.readouterr().err


def test_existing_subcommand_arguments():
    args = build_parser().parse_args(["serve", "--host", "0.0.0.0", "--port", "8080"])

    assert args.command == "serve"
    assert args.host == "0.0.0.0"
    assert args.port == 8080
