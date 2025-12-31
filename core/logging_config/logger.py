import logging        # Python logging module
import os             # Access environment variables
from dotenv import load_dotenv  # Load .env file

# Load .env variables
load_dotenv()

# Read log level from .env (default INFO)
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

# Configure global logging format
logging.basicConfig(
    level=LOG_LEVEL,  # Set log level
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

# Reduce SQLAlchemy log noise
logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING) #warning and error message will be display

# Function to get logger by name
def get_logger(name: str):
    return logging.getLogger(name)
