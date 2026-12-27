from pathlib import Path
import pandas as pd


def load_dataset(file_path: str) -> pd.DataFrame:

    path = Path(file_path)
    extension = path.suffix.lower()

    if extension == ".csv":
        df = pd.read_csv(path)

    elif extension == ".xlsx":
        df = pd.read_excel(path)

    elif extension == ".json":
        df = pd.read_json(path)

    else:

        raise ValueError(f"{extension} is not supported.")

    return df
