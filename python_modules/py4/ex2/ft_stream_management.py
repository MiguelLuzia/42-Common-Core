#!/usr/bin/env python3

import sys
import typing


def ft_ancient_text() -> tuple[str, bool]:
    success: bool = True

    if (len(sys.argv) != 2):
        print("Usage: ft_stream_management.py <file>")
        return ("", False)
    try:
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Accessing file '{sys.argv[1]}'")
        f: typing.IO[str] = open(sys.argv[1], "r")
    except OSError as e:
        print(
            f"[STDERR] Error opening file '{sys.argv[1]}': {e}",
            file=sys.stderr
            )
        return ("", False)

    try:
        text: str = f.read()

        print("---\n")
        print(text)
        print("---")
    except UnicodeDecodeError as e:
        print(
            f"[STDERR] Error reading file '{sys.argv[1]}': {e}",
            file=sys.stderr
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

    print("Enter new file name (or empty): ", end="")
    sys.stdout.flush()
    try:
        f_name: str = sys.stdin.readline()
    except KeyboardInterrupt:
        print("\n[STDERR] Not saving data.", file=sys.stderr)
        return

    if f_name == "":
        print()

    f_name = f_name.rstrip("\n")
    if f_name == "":
        print("Not saving data.")
        return
    print(f"Saving data to '{f_name}'")

    try:
        new_f: typing.IO[str] = open(f_name, "w")
    except OSError as e:
        print(f"[STDERR] Error opening file '{f_name}': {e}", file=sys.stderr)
        print("Data not saved.")
        return

    try:
        try:
            new_f.write(text)
        finally:
            new_f.close()
    except OSError as e:
        print(f"[STDERR] Error writing file '{f_name}': {e}", file=sys.stderr)
        print("Data not saved.")
    else:
        print(f"Data saved in file '{f_name}'.")


if __name__ == "__main__":
    ctx = ft_ancient_text()
    if (ctx[1]):
        ft_archive_creation(ctx[0])
