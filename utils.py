import logging
from pathlib import Path


def setup_logging():
    """Configure project logging."""

    log_folder = Path("logs")
    log_folder.mkdir(exist_ok=True)

    logging.basicConfig(
        filename=log_folder / "campus_pulse.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        force=True
    )

    logging.info("Campus Pulse project started")