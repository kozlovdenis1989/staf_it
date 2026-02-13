import pytest
from main import main


@pytest.fixture
def create_csv(tmp_path):
    def _create(name, content):
        file = tmp_path / name
        file.write_text(content, encoding="utf-8")
        return str(file)
    return _create


def test_file_not_found(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["--files", "non_existent.csv", "--report", "average-gdp"])
    
    assert excinfo.value.code == 1
    captured = capsys.readouterr()
    assert "Error" in captured.out


@pytest.mark.parametrize("args", [
    ([]),
    (["--files", "1.csv"]),
    (["--report", "average-gdp"]),
])
def test_invalid_cli_args(args):
    with pytest.raises(SystemExit):
        main(args)


def test_corrupt_csv_values(create_csv, capsys):
    f = create_csv("broken.csv", "country,gdp\nUSA,not_a_number\nGermany,4000\n")
    
    main(["--files", f, "--report", "average-gdp"])
    
    captured = capsys.readouterr()
    
    assert "Germany" in captured.out
    assert "USA" not in captured.out