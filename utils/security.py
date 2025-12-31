import os
import jwt
from passlib.context import CryptContext
from datetime import timedelta
from utils.common import utc_now


# ---------------- JWT CONFIGURATION ----------------

# Secret key used to SIGN and VERIFY JWT tokens
# Must be kept secret and stored in .env file
SECRET_KEY = os.getenv("SECRET_KEY")

# Algorithm used for JWT encoding/decoding
# HS256 = HMAC + SHA-256 (symmetric encryption)
ALGORITHM = "HS256"

# Token expiry duration (in minutes)
# Read from .env, default is 30 minutes
ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30)
)


# ---------------- PASSWORD HASHING CONFIG ----------------

# CryptContext manages password hashing & verification
# Argon2 is a secure and recommended hashing algorithm
pwd_context = CryptContext(
    schemes=["argon2"],
    deprecated="auto"
)


# ---------------- HASH PASSWORD ----------------
def hash_password(password: str) -> str:
    """
    Takes a plain-text password and returns a hashed password.
    Used while registering or updating user passwords.
    """
    return pwd_context.hash(password)


# ---------------- VERIFY PASSWORD ----------------
def verify_password(password: str, hashed: str) -> bool:
    """
    Compares plain-text password with stored hashed password.
    Returns True if they match, otherwise False.
    Used during login authentication.
    """
    return pwd_context.verify(password, hashed)


# ---------------- CREATE JWT ACCESS TOKEN ----------------
def create_access_token(user_id: int) -> str:
    """
    Generates a JWT access token for a specific user.

    Payload contains:
    - user_id → identifies the logged-in user
    - exp → token expiration time

    The token is later verified in authorization dependencies.
    """

    # Calculate token expiration time (current UTC + expiry minutes)
    expire = utc_now() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    # Data stored inside the JWT token
    payload = {
        "user_id": user_id,
        "exp": expire
    }

    # Encode payload into JWT string using secret key and algorithm
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
