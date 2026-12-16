#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    return (int(temp_str))


def test_temperature() -> None:
    data = "25"
    print(f"\nInput data is '{data}'")
    try:
        temp = input_temperature(data)
        print(f"Temperature is now {temp}°C")
    except ValueError:
        print("Caught input_temperature error: "
              f"invalid literal for int() with base 10: '{data}'")

    data = "abc"
    print(f"\nInput data is '{data}'")
    try:
        temp = input_temperature(data)
        print(f"Temperature is now {temp}°C")
    except ValueError:
        print("Caught input_temperature error: "
              f"invalid literal for int() with base 10: '{data}'")

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    test_temperature()
