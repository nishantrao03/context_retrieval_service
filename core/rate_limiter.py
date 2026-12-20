
import os

from dotenv import load_dotenv
from slowapi import Limiter
from slowapi.util import get_remote_address

load_dotenv()

rate_limit = os.getenv("CRS_RATE_LIMIT")

if not rate_limit:
    raise RuntimeError("CRS_RATE_LIMIT is not configured in .env")

limiter = Limiter(
    key_func=get_remote_address,
    default_limits=[rate_limit],
)
