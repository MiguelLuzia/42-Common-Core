#!/usr/bin/env python3

import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")

    n = len(sys.argv)
    if (n == 1):
        print("No arguments provided!")
    else:
        print(f"Arguments received: {n - 1}")
        i = 1
        for arg in sys.argv[1:]:
            print(f"Argument {i}: {arg}")
            i += 1

    print(f"Total arguments: {n}\n")
