import logging

def get_logger():
    logger = logging.getLogger("QA-Automation")
    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler("reports/automation.log")
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(formatter)

    if not logger.handlers:
        logger.addHandler(file_handler)

    return logger
