#!/usr/bin/env python3

import random


PLAYER_LIST = [
    'Alice',
    'bob',
    'Charlie',
    'dylan',
    'Emma',
    'Gregory',
    'john',
    'kevin',
    'Liam'
    ]


if __name__ == "__main__":
    print("=== Game Data Alchemist ===")
    print(f"\nInitial list of players: {PLAYER_LIST}")

    all_caps_names = [p.capitalize() for p in PLAYER_LIST]
    print(f"New list with all names capitalized: {all_caps_names}")

    only_caps_names = [p for p in PLAYER_LIST if p == p.capitalize()]
    print(f"New list of capitalized names only: {only_caps_names}")

    scores = {p: random.randint(1, 1000) for p in all_caps_names}
    print(f"\nScore dict: {scores}")

    average = round(sum([scores[p] for p in scores]) / len(scores), 2)
    print(f"Score average is {average}")

    hi_scores = {p: scores[p] for p in scores if scores[p] > average}
    print(f"High scores: {hi_scores}")
