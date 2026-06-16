import logging


def setup_logging(log_file="smart_energy.log"):
    """Configure the root logger once at application startup.

    Attaches two handlers:
    - StreamHandler  : hiển thị log trên terminal / PyCharm Run console.
    - FileHandler    : ghi toàn bộ log vào file (mặc định smart_energy.log).

    All feature modules use logging.getLogger(__name__).
    This function must be called exactly once, in main.py.

    Args:
        log_file (str): Path to the output log file.
    """
    fmt = "%(asctime)s - %(levelname)s - %(message)s"
    datefmt = "%Y-%m-%d %H:%M:%S"
    formatter = logging.Formatter(fmt=fmt, datefmt=datefmt)

    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)

    # --- Handler 1: terminal / PyCharm console ---
    stream_handler = logging.StreamHandler()
    stream_handler.setLevel(logging.DEBUG)
    stream_handler.setFormatter(formatter)

    # --- Handler 2: file log ---
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    root_logger.addHandler(stream_handler)
    root_logger.addHandler(file_handler)