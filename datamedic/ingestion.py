import logging
import pandas as pd

from datamedic.validation import validate_file, validate_dataframe

logger = logging.getLogger(__name__)


def load_dataset(file_path: str) -> pd.DataFrame:
    """
    Load a dataset from a CSV, Excel, or JSON file.

    Args:
        file_path: Path to the dataset.

    Returns:
        A pandas DataFrame.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the format is unsupported or the dataset is invalid.
    """

    logger.info("Loading dataset: %s", file_path)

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

    logger.info(
        "Dataset loaded successfully: %s rows, %s columns",
        df.shape[0],
        df.shape[1]
    )

    return df