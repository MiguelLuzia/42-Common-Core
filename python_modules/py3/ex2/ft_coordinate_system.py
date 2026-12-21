#!/usr/bin/env python3

import math


class SizeError(Exception):
    def __init__(self, message: str = "Invalid syntax") -> None:
        super().__init__(message)


def get_player_pos() -> tuple[float, float, float]:
    while True:
        try:
            coordinatestext = input("Enter new coordinates as floats in "
                                    "format 'x,y,z': ")
            coordinatesarr = coordinatestext.split(',')

            if (len(coordinatesarr) != 3):
                raise SizeError

            i = 0
            x = float(coordinatesarr[i])
            i += 1
            y = float(coordinatesarr[i])
            i += 1
            z = float(coordinatesarr[i])

            coordinates = (x, y, z)
            return (coordinates)
        except SizeError as e:
            print(e)
        except ValueError as e:
            print(f"Error on parameter '{coordinatesarr[i]}': {e}")


if __name__ == "__main__":
    print("=== Game Coordinate System ===")

    print("\nGet a first set of coordinates")

    c1 = get_player_pos()
    x1 = c1[0]
    y1 = c1[1]
    z1 = c1[2]

    print(f"Got a first tuple: {c1}")
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    center_d = round(math.sqrt((0-x1)**2 + (0-y1)**2 + (0-z1)**2), 4)
    print(f"Distance to center: {center_d}")

    print("\nGet a second set of coordinates")
    c2 = get_player_pos()
    x2 = c2[0]
    y2 = c2[1]
    z2 = c2[2]

    d2 = round(math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2), 4)
    print(f"Distance between the 2 sets of coordinates: {d2}")
