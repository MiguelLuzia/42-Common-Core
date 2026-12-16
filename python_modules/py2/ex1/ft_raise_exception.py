#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    try:
        temp = int(temp_str)
    except ValueError:
        raise

    if (0 > temp or 40 < temp):
        raise ValueError("limit")

    return (temp)


def test_temperature() -> None:
    data = "25"
    print(f"\nInput data is '{data}'")
    try:
        temp = input_temperature(data)
        print(f"Temperature is now {temp}°C")
    except ValueError as error:
        if error.args == ("limit",):
            if (int(data) > 40):
                print(f"Caught input_temperature error: {data}°C is "
                      "too hot for plants (max 40°C)")
            else:
                print(f"Caught input_temperature error: {data}°C is "
                      "too cold for plants (min 0°C)")
        else:
            print("Caught input_temperature error: "
                  f"invalid literal for int() with base 10: '{data}'")

    data = "abc"
    print(f"\nInput data is '{data}'")
    try:
        temp = input_temperature(data)
        print(f"Temperature is now {temp}°C")
    except ValueError as error:
        if error.args == ("limit",):
            if (int(data) > 40):
                print(f"Caught input_temperature error: {data}°C is "
                      "too hot for plants (max 40°C)")
            else:
                print(f"Caught input_temperature error: {data}°C is "
                      "too cold for plants (min 0°C)")
        else:
            print("Caught input_temperature error: "
                  f"invalid literal for int() with base 10: '{data}'")

    data = "100"
    print(f"\nInput data is '{data}'")
    try:
        temp = input_temperature(data)
        print(f"Temperature is now {temp}°C")
    except ValueError as error:
        if error.args == ("limit",):
            if (int(data) > 40):
                print(f"Caught input_temperature error: {data}°C is "
                      "too hot for plants (max 40°C)")
            else:
                print(f"Caught input_temperature error: {data}°C is "
                      "too cold for plants (min 0°C)")
        else:
            print("Caught input_temperature error: "
                  f"invalid literal for int() with base 10: '{data}'")

    data = "-50"
    print(f"\nInput data is '{data}'")
    try:
        temp = input_temperature(data)
        print(f"Temperature is now {temp}°C")
    except ValueError as error:
        if error.args == ("limit",):
            if (int(data) > 40):
                print(f"Caught input_temperature error: {data}°C is "
                      "too hot for plants (max 40°C)")
            else:
                print(f"Caught input_temperature error: {data}°C is "
                      "too cold for plants (min 0°C)")
        else:
            print("Caught input_temperature error: "
                  f"invalid literal for int() with base 10: '{data}'")

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    test_temperature()
