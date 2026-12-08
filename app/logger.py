import logging
import sys
from version import __version__


def get_logger(name: str = "flight_tracker") -> logging.Logger:
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(
        logging.Formatter(f"%(asctime)s | %(levelname)s | v{__version__} | %(message)s")
    )
    logger.addHandler(handler)
    logger.propagate = False
    return logger