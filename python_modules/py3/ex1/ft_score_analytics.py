#!/usr/bin/env python3

import sys

if __name__ == "__main__":
    print("=== Player Score Analytics ===")

    scores: list[int] = []
    i = 0
    j = 1
    while (j < len(sys.argv)):
        try:
            scores = scores + [int(sys.argv[j])]
            i += 1
        except ValueError:
            print(f"Invalid parameter: '{sys.argv[j]}'")
        j += 1

    if (i == 0):
        print(
            "No scores provided. Usage: python3 "
            "ft_score_analytics.py <score1> <score2> ..."
            )
    else:
        print(f"Scores processed: {scores}")
        print(f"Total players: {i}")
        print(f"Total score: {sum(scores)}")
        print(f"Average score: {(sum(scores) / i):.1f}")
        print(f"High score: {max(scores)}")
        print(f"Low score: {min(scores)}")
        print(f"Score range: {max(scores) - min(scores)}")

    print("")
