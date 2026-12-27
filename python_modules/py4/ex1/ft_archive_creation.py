#!/usr/bin/env python3

import sys
import typing


def ft_ancient_text() -> tuple[str, bool]:
    success: bool = True

    if (len(sys.argv) != 2):
        print("Usage: ft_archive_creation.py <file>")
        return ("", False)
    try:
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Accessing file '{sys.argv[1]}'")
        f: typing.IO[str] = open(sys.argv[1], "r")
    except OSError as e:
        print(
            f"Error opening file '{sys.argv[1]}': {e}"
            )
        return ("", False)

    try:
        text: str = f.read()

        print("---\n")
        print(text)
        print("---")
    except UnicodeDecodeError as e:
        print(
            f"Error reading file '{sys.argv[1]}': {e}"
            )
        success = False
    finally:
        f.close()
        print(f"File '{sys.argv[1]}' closed.\n")

    if (success):
        return (text, success)
    else:
        return ("", success)


def ft_archive_creation(text: str) -> None:
    print("Transform data:")
    lines = text.splitlines()
    text = ""
    for line in lines:
        text += line + "#\n"

    print("---\n")
    print(text)
    print("---")

    try:
        f_name: str = input("Enter new file name (or empty): ")
    except (EOFError, KeyboardInterrupt):
        print("\nNot saving data.")
        return

    if f_name == "":
        print("Not saving data.")
        return
    print(f"Saving data to '{f_name}'")

    try:
        new_f: typing.IO[str] = open(f_name, "w")
    except OSError as e:
        print(f"Error opening file '{f_name}': {e}")
        print("Data not saved.")
        return

    try:
        try:
            new_f.write(text)
        finally:
            new_f.close()
    except OSError as e:
        print(f"Error writing file '{f_name}': {e}")
        print("Data not saved.")
    else:
        print(f"Data saved in file '{f_name}'.")


if __name__ == "__main__":
    ctx = ft_ancient_text()
    if (ctx[1]):
        ft_archive_creation(ctx[0])
