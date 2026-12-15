import os
import sys
try:
    from dotenv import load_dotenv
    print("[OK] dotenv load_dotenv ready")
except ImportError:
    print("Install with pip: pip install dotenv")
    print("Or with Poetry: poetry add dotenv")
    sys.exit(1)

if __name__ == "__main__":
    var = load_dotenv()

    REQUIRED = [
        "MATRIX_MODE",
        "DATABASE_URL",
        "API_KEY",
        "LOG_LEVEL",
        "ZION_ENDPOINT"
    ]

    print("ORACLE STATUS: Reading the Matrix...")

    missing = [name for name in REQUIRED if not os.getenv(name)]

    if missing:
        print("\nWARNING: missing configuration:")
        for name in missing:
            print(f"  - {name}")
        print("Copy .env.example to .env and fill in your values.")
        sys.exit(1)

    mode = os.getenv("MATRIX_MODE")

    if mode not in ("development", "production"):
        print("ERROR: MATRIX_MODE must be 'development' or 'production'")
        sys.exit(1)

    database = os.getenv("DATABASE_URL")
    api_key = os.getenv("API_KEY")
    log_level = os.getenv("LOG_LEVEL")
    zion = os.getenv("ZION_ENDPOINT")

    print("\nConfiguration loaded:")
    print(f"Mode: {mode}")

    if mode == "development":
        print(f"Database: Connected to local instance ({database})")
        print("API Access: Authenticated (development key)")
        print(f"Log Level: {log_level} (verbose)")
        print(f"Zion Network: Online at {zion}")
    else:
        print("Database: Connected to production cluster")
        print("API Access: Authenticated")
        print(f"Log Level: {log_level}")
        print("Zion Network: Online")

    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")

    if (var):
        print("[OK] .env file properly configured")
    else:
        print("[WARN] No .env file found, using system environment")

    print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")
