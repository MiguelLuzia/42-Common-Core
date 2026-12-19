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


def water_plant(plant_name):
    if (plant_name != plant_name.capitalize()):
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
    print(f"Watering {plant_name}: [OK]")


def test_watering_system():
    plants = ["Tomato", "Lettuce", "Carrots"]
    print("\nTesting valid plants...")
    try:
        print("Opening watering system")
        for plant in plants:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
    finally:
        print("Closing watering system")

    plants1 = ["Tomato", "lettuce", "Carrots"]
    print("\nTesting invalid plants...")
    try:
        print("Opening watering system")
        for plant in plants1:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
    finally:
        print("Closing watering system")

    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    test_watering_system()