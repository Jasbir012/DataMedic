import pandas as pd

from datamedic.validation import validate_file, validate_dataframe


def load_dataset(file_path: str) -> pd.DataFrame:
    """Load and validate a dataset."""

    path = validate_file(file_path)
    extension = path.suffix.lower()

    try:
        if extension == ".csv":
            df = pd.read_csv(path)

        elif extension == ".xlsx":
            df = pd.read_excel(path)

        elif extension == ".json":
            df = pd.read_json(path)

        else:
            raise ValueError(f"Unsupported format: {extension}")

    except Exception as e:
        raise ValueError(f"Unable to read dataset: {path}") from e

    validate_dataframe(df)

    return df