from core.api_response import error_response
# ---------------- Validation Exception ----------------
def validation_exception(message: str = "Validation failed"):
    # This function is used when input validation fails
    # Example: password too short, username invalid, etc.

    from core.api_response import error_response
    # Imports error_response function lazily
    # Lazy import avoids circular import issues

    return error_response(message=message)
    # Returns a custom APIResponse object with:
    # status = False
    # data = None
    # message = provided validation error messager


# ---------------- Not Found Exception ----------------
def not_found_exception(message: str = "Not found"):
    # This function is used when a requested resource is not found
    # Example: user_id does not exist in database

    from core.api_response import error_response
    # Importing error_response only when function is called

    return error_response(message=message)
    # Returns APIResponse with:
    # status = False
    # data = None
    # message = "Not found" or custom message

class HolidayException(Exception):
    def __init__(self, message=str):
        
        return error_response(message=message)
