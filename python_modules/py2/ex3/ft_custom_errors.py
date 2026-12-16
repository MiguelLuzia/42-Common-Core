#!/usr/bin/env python3

class GardenError(Exception):
    def __init__(self, message="Garden Error"):
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message="Unknown plant error"):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message="Water error"):
        super().__init__(message)


def check_plant_health():
    raise PlantError("The tomato plant is wilting!")


def check_water_tank():
    raise WaterError("Not enough water in the tank!")


def test_custom_errors():
    print("\nTesting PlantError...")
    try:
        check_plant_health()
    except PlantError as error:
        print(f"Caught PlantError: {error}")

    print("\nTesting WaterError...")
    try:
        check_water_tank()
    except WaterError as error:
        print(f"Caught WaterError: {error}")

    print("\nTesting catching all garden errors...")
    try:
        check_plant_health()
    except GardenError as error:
        print(f"Caught GardenError: {error}")

    try:
        check_water_tank()
    except GardenError as error:
        print(f"Caught GardenError: {error}")

    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    test_custom_errors()
