#!/usr/bin/env python3

import os
import sys
import site
# import importlib
# import pandas
# import numpy


# python3 -m venv lab_env
# source lab_env/bin/activate
# deactivate

if __name__ == "__main__":
    if sys.prefix != sys.base_prefix:
        print("\nLABORATORY STATUS: The laboratory is sealed\n")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
        print(f"Environment Path: {sys.prefix}")

        print("\nSUCCESS: You are working in an isolated environment!")
        print(
            "Safe to install reagents without affecting "
            "the global system.\n"
            )

        paths = site.getsitepackages()
        print("Reagent installation path:")
        print(paths[0] if paths else "Could not find the package path")
        print("\nGlobal installation path (not affected):")
        for path in site.getsitepackages([sys.base_prefix]):
            print(path)
    else:
        print("LABORATORY STATUS: You are working in the open\n")

        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected\n")

        print("WARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.\n")

        print("Global installation path:")
        for path in site.getsitepackages():
            print(path)
        print()

        print("To seal the laboratory, run:")
        print("python3 -m venv lab_env")
        print("source lab_env/bin/activate # On Unix")
        print(r"lab_env\Scripts\activate # On Windows")

        print("\nThen run this program again.")
