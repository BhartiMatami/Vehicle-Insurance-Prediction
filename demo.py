# below code is to ckeck the logging config
# from src.logger import logging

# logging.debug("this is a debug message")
# logging.info("this is an info message")
# logging.warning("this is a warning message")
# logging.error("this is an error message")
# logging.critical("this is a critical message")

# below code is to ckeck the exception config
from src.logger import logging
from src.exceptions import MyExceptiopn
import sys

try:
    a = 1+'Z'
except Exception as e:
    logging.info(e)
    raise MyExceptiopn(e, sys) from e