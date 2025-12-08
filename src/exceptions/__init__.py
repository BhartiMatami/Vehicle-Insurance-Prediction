import sys
import logging

def error_message_detail(error: Exception,error_details: sys) -> str:
    """
    Extract details error informatiopn including file name , line number and the error message

    :param error: the exception that occured.
    :param error_details: the sys module to access trackback details.
    :return: A formated error message string.
    """
    # Extract traceback details (exception information)
    _, _, exc_tb = error_details.exc_info()

    # get the file name where the exception occured
    file_name = exc_tb.tb_frame.f_code.co_filename

    # create a formatted error message string with file name
    line_number = exc_tb.tb_lineno
    error_message = f"Error occurred in python script: [{file_name}] at line number [{line_number}]: {str(error)}"

    # log the error for better tracking
    logging.error(error_message)

    return error_message

class MyExceptiopn(Exception):
    """
    custom exception class for handling errors in the US visa application
    """
    def __init__(self, error_message: str,error_details: sys):
        """
        Initializes the USvisaException with a details error message

        :param error_message: A string describing the error
        :param error_details: the sys module to access traceback details.
        """

        # call the base class constructor with the error message
        super().__init__(error_message)

        # format the detailed error message using the error_message_details function
        self.error_message = error_message_detail(error_message,error_details)

    def __str__(self) -> str:
        """
        Return the string representation of the error message
        """
        return self.error_message