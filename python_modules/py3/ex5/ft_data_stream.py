#!/usr/bin/env python3

import typing
import random


NAMES = [
    "bob",
    "alice",
    "dylan",
    "charlie"
]


ACTIONS = [
    "run",
    "eat",
    "sleep",
    "grab",
    "move",
    "climb",
    "swim",
    "release",
    "use"
]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        name = random.choice(NAMES)
        action = random.choice(ACTIONS)
        yield (name, action)


def consume_event(
        event_list: list[tuple[str, str]]
        ) -> typing.Generator[tuple[str, str], None, None]:
    while (len(event_list) != 0):
        i = random.randrange(len(event_list))
        x = event_list[i]
        del event_list[i]
        yield x


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    events = gen_event()
    for i in range(1000):
        event = next(events)
        print(
            f"Event {i}: Player {event[0]} did action {event[1]}"
        )

    event_list: list[tuple[str, str]] = []
    for i in range(10):
        event = next(events)
        event_list = event_list + [event]

    print(f"Built list of 10 events: {event_list}")

    for event in consume_event(event_list):
        print(
            f"Got event from list: {event}"
        )
        print(
            f"Remains in list: {event_list}"
        )
