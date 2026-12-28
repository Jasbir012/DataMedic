import logging
import sys
from pathlib import Path


def setup_logger() -> None:

    log_dir = Path("logs")
    log_dir.mkdir(exist_ok = True)

    logging.basicConfig(
        level = logging.INFO,
        format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers = [
            logging.FileHandler(
                log_dir /"datamedic.log", encoding = "utf-8"
            ),
            logging.StreamHandler()
        ]
    )
