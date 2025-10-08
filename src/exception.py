import sys
from src.logger import logging
def custom_error_message(error, error_details:sys):
    _, _, error_tb = error_details.exc_info()
    line_number = error_tb.tb_lineno
    file_name = error_tb.tb_frame.f_code.co_filename
    error_message = f"here is the error line {line_number}, name {file_name}, error {str(error)} "
    return error_message


class ErrorException(Exception):
    def __init__(self, error_message, error_details:sys):
        super().__init__(error_message)
        self.error_message = custom_error_message(error_message, error_details)

    def __str__(self):
        return self.error_message   
    

