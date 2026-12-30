#!/usr/bin/env python3

import importlib
from importlib.metadata import version

if __name__ == "__main__":
    print("\nREAGENT STATUS: Loading reagents...\n")

    packages = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready",
    }

    missing = []

    print("Checking dependencies:")

    for package, description in packages.items():
        try:
            importlib.import_module(package)
            ver = version(package)
            print(f"[OK] {package} ({ver}) - {description}")
        except ImportError:
            print(f"[MISSING] {package}")
            missing.append(package)

    print("\npip vs Poetry:")
    print(
        "    requirements.txt declares what to "
        "install; pip resolves it at install time."
        )
    print(
        "    pyproject.toml declares the same "
        "constraints, and Poetry pins the resolved"
        )
    print("    versions in poetry.lock so every install is identical.")

    if missing:
        print(
            "\nSome reagents are missing. "
            "Install them with (from the root of the repository):"
            )
        print("pip:     pip install -r ex0/requirements.txt")
        print("Poetry:  poetry -P ex0 install")
    else:
        print("\nAll reagents present and accounted for.")
