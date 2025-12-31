import uuid
from datetime import datetime

# Generate a unique identifier (UUID)
def generate_uuid() -> str:
    return str(uuid.uuid4())

# Get current UTC time
def utc_now() -> datetime:
    return datetime.utcnow()


