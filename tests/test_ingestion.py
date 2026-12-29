import pytest
import pandas as pd

from datamedic.ingestion import load_dataset


def test_valid_csv(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text("Name,Age\nAlex,25\nSarah,30")


    df = load_dataset(str(file))

    assert isinstance(df, pd.DataFrame)
    assert df.shape == (2, 2)
    assert df.columns.tolist() == ["Name", "Age"]


def test_missing_file(tmp_path):
        file = tmp_path / "missing.csv"


        with pytest.raises(FileNotFoundError):
            load_dataset(str(file))


def test_unsupported_format(tmp_path):
    file = tmp_path / "test.txt"
    file.write_text("hello world")

    with pytest.raises(ValueError):
        load_dataset(str(file))


def test_empty_file(tmp_path):
    file = tmp_path / "empty.csv"
    file.touch()


    with pytest.raises(ValueError):
        load_dataset(str(file))


def test_empty_dataframe(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text("Name, Age")

    with pytest.raises(ValueError):
        load_dataset(str(file))


def test_corrupted_json(tmp_path):
    file = tmp_path / "test.json"
    file.write_text("Invalid JSON")

    with pytest.raises(ValueError):
        load_dataset(str(file))


def test_load_valid_json(tmp_path):
    file = tmp_path / "test.json"
    file.write_text('[{"Name": "Sarah", "Age": 25}]')

    df = load_dataset(str(file))

    assert df.shape == (1, 2)


def test_load_excel(tmp_path):
    file = tmp_path / "test.xlsx"

    original =pd.DataFrame({
        "Name":["Alex","Sarah"],
        "Age":[25,35]
    })

    original.to_excel(file, index = False)

    df = load_dataset(str(file))

    pd.testing.assert_frame_equal(df, original)


