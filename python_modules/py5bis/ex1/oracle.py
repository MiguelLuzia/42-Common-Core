#!/usr/bin/env python3

import sys
import os

try:
    from dotenv import load_dotenv
    dotenv_success = True
except ImportError:
    dotenv_success = False

ALL_VARS = (
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT"
    )

"""
python3 -m venv lab_env
source lab_env/bin/activate
deactivate

cp ex1/.env.example ex1/.env
"""

if __name__ == "__main__":
    print("\nORACLE STATUS: Consulting the configuration...\n")

    dirc = os.path.dirname(os.path.abspath(__file__))
    env_path = os.path.join(dirc, ".env")

    came_from_shell = [n for n in ALL_VARS if n in os.environ]
    if dotenv_success:
        load_dotenv(env_path)
    else:
        print("[CRITICAL] python-dotenv not installed.")
        print("Install with: pip install -r ex1/requirements.txt")
        print("Exiting the program...")
        sys.exit(1)

    matrix_mode = os.environ.get("MATRIX_MODE")
    dtbs_url = os.environ.get("DATABASE_URL")
    api_key = os.environ.get("API_KEY")
    log_level = os.environ.get("LOG_LEVEL", "")
    zion_endpoint = os.environ.get("ZION_ENDPOINT")

    errors = False

    if matrix_mode not in ("development", "production"):
        print(
            "\n[WARNING] Invalid or missing "
            "MATRIX_MODE. Using 'development'...\n"
            )
        matrix_mode = "development"
        errors = True

    data_okisgood = "Connected to local instance"
    data_isbad = "Not connected to local instance"
    if dtbs_url:
        data_status = data_okisgood
    else:
        if matrix_mode == "development":
            print("[WARNING] Missing DATABASE_URL")
        data_status = data_isbad
        errors = True

    if api_key:
        api_access = "Authenticated"
    else:
        if matrix_mode == "development":
            print("[WARNING] Missing API_KEY")
        api_access = "Not authenticated"
        errors = True

    levels = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")
    if log_level.upper() not in levels:
        if matrix_mode == "development":
            print(
                "[WARNING] Invalid or missing LOG_LEVEL. "
                "Assigning default log level based on MATRIX_MODE..."
                )
        log_level = "DEBUG" if matrix_mode == "development" else "INFO"
        errors = True
    else:
        log_level = log_level.upper()

    if zion_endpoint:
        r_network = "Online"
    else:
        if matrix_mode == "development":
            print(
                "[WARNING] Missing ZION_ENDPOINT. "
                "Remote Network assigned as 'Offline'..."
                )
        r_network = "Offline"
        errors = True

    if errors:
        print()

    print("Configuration loaded:")
    print(f"Mode: {matrix_mode}")
    print(f"Database: {data_status}")
    print(f"API Access: {api_access}")
    print(f"Log Level: {log_level}")
    print(f"Remote Network: {r_network}")

    print("\nConfiguration security check:")

    ignored = False
    exposed = False

    git_ignore_path = os.path.join(dirc, ".gitignore")
    try:
        with open(git_ignore_path) as f:
            ignore_ctn = f.read()
        ign_ctn_lines = ignore_ctn.splitlines()
        ignored = ".env" in ign_ctn_lines
    except (OSError, UnicodeDecodeError) as e:
        if matrix_mode == "development":
            print(f"{e}")

    try:
        with open(__file__) as f:
            code = f.read()
        exposed = api_key is not None and api_key in code
    except (OSError, UnicodeDecodeError) as e:
        if matrix_mode == "development":
            print(f"{e}")

    if not api_key:
        if (matrix_mode == "development"):
            print("[MISSING] No API key available")
    elif not exposed:
        print("[OK] No hardcoded secrets detected")
    else:
        if matrix_mode == "development":
            print("[WARNING] Hardcoded secrets detected!")

    if ignored:
        print("[OK] .env file properly ignored by git")
    else:
        if matrix_mode == "development":
            print("[WARNING] .env file not ignored by git")

    print("[OK] Production overrides available")
    if came_from_shell and matrix_mode == "development":
        print("     From shell: " + ", ".join(came_from_shell))

    print("\nThe Oracle sees all configurations.")
