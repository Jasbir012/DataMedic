from pathlib import Path
import pandas as pd

SUPPORTED_FORMATS = {".csv", ".xlsx", ".json"}


def validate_file(file_path: str) -> Path:
    """Validate a file before loading it."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    if not path.is_file():
        raise ValueError(f"Not a valid file: {path}")

    if path.suffix.lower() not in SUPPORTED_FORMATS:
        raise ValueError(f"Unsupported format: {path.suffix}")

    if path.stat().st_size == 0:
        raise ValueError("The file is empty.")

    return path


def validate_dataframe(df: pd.DataFrame) -> None:
    """Check whether the loaded dataset contains data."""

    if df.empty:
        raise ValueError("The dataset contains no rows or columns.")