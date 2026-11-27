"""Characterization tests: pin current CLI behaviour before refactoring."""
from expense_splitter.cli import main


def test_add_and_balance(tmp_path, capsys):
    f = str(tmp_path / "e.json")
    main(["--file", f, "add", "pizza", "30", "ali", "ali,dana,timur"])
    main(["--file", f, "balance"])
    out = capsys.readouterr().out.splitlines()
    assert out == ["added: pizza", "ali gets back 20.00", "dana owes 10.00", "timur owes 10.00"]


def test_percent_mode_via_cli(tmp_path, capsys):
    f = str(tmp_path / "e.json")
    main(["--file", f, "add", "taxi", "50", "dana", "ali,dana",
          "--mode", "percent", "--weights", "ali=60,dana=40"])
    main(["--file", f, "balance"])
    out = capsys.readouterr().out.splitlines()
    assert out[1:] == ["dana gets back 30.00", "ali owes 30.00"]


def test_export(tmp_path, capsys):
    f = str(tmp_path / "e.json")
    csv_path = tmp_path / "out.csv"
    main(["--file", f, "add", "pizza", "30", "ali", "ali,dana", "--category", "food"])
    main(["--file", f, "export", str(csv_path)])
    assert "exported 1 expenses" in capsys.readouterr().out
    assert csv_path.read_text().splitlines()[1] == "pizza,30.0,ali,food"
