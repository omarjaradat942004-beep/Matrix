import os
import sys
from dotenv import load_dotenv

load_dotenv()

required = ["MATRIX_MODE", "DATABASE_URL", "API_KEY",
            "LOG_LEVEL", "ZION_ENDPOINT"]
missing = [name for name in required if not os.getenv(name)]

if missing:
    print("ERROR: missing configuration:", ", ".join(missing))
    print("Add them to your .env file (see .env.example).")
    sys.exit(1)


mode = os.getenv("MATRIX_MODE")

if mode not in ("development", "production"):
    print("ERROR: MATRIX_MODE must be 'development' or 'production'")
    sys.exit(1)


if mode == "development":
    print("DEV: detailed output on")
    print("Database:", os.getenv("DATABASE_URL"))
else:
    print("PROD: details hidden")
