from functools import wraps    # Preserves original function metadata
from core.logging_config.logger import get_logger   # Import custom logger

# Create a logger instance with application name
logger = get_logger("EnterpriseUserAPI")

# Decorator to log API requests and responses
def api_logger(func):
    @wraps(func)        # Keeps original function name and docs
    async def wrapper(*args, **kwargs):    
        try:
            # Log when API request starts
            logger.info(f"Request received: {func.__name__}")
            # Call the actual API function
            response = await func(*args, **kwargs)
            # Log success after function executes
            logger.info(f"Request succeeded: {func.__name__}")
            # Return API response
            return response
        
        except Exception as exceptions:
            # Log any exception raised in API
            logger.error(f"Exception in {func.__name__}: {str(exceptions)}")
            # Re-raise exception so FastAPI can handle it
            raise 
    return wrapper
