#!/usr/bin/env python3

import random


ACHIEVEMENTS: list[str] = [
    'Crafting Genius',
    'World Savior',
    'Master Explorer',
    'Collector Supreme',
    'Untouchable',
    'Boss Slayer',
    'Strategist',
    'Speed Runner',
    'Survivor',
    'Treasure Hunter',
    'Unstoppable',
    'Hidden Path Finder',
    'First Steps',
    'Sharp Mind'
]


def gen_player_achievements() -> set[str]:
    pool_len = len(ACHIEVEMENTS)
    n = random.randint(4, pool_len - 2)
    sample = set(random.sample(ACHIEVEMENTS, n))
    return (sample)


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")

    players = [
        "Alice",
        "Bob",
        "Charlie",
        "Dylan"
    ]

    p_achiev = [
        gen_player_achievements(),
        gen_player_achievements(),
        gen_player_achievements(),
        gen_player_achievements()
    ]

    i = 0
    while (i < len(players)):
        print(
            f"Player {players[i]}: {p_achiev[i]}"
            )
        i += 1

    print(
        f"\nAll distinct achievements: {set.union(*p_achiev)}\n"
        )

    print(
        f"Common achievements: {set.intersection(*p_achiev)}\n"
        )

    i = 0
    while (i < len(players)):
        rest = p_achiev[:i] + p_achiev[i + 1:]
        this = p_achiev[i].difference(*rest)
        print(
            f"Only {players[i]} has: {this}"
            )
        i += 1

    print("")

    complete = set(ACHIEVEMENTS)
    i = 0
    while (i < len(players)):
        missing = complete.difference(p_achiev[i])
        print(
            f"{players[i]} is missing: {missing}"
            )
        i += 1
