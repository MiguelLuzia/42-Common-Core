#!/usr/bin/env python3

def ft_len(text: str) -> int:
    count: int = 0
    for character in text:
        count += 1
    return count


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name

        if height < 0:
            self._height: float = 15.0
            print(
                f"{self._name}: Error, height can't be negative, "
                "assigning default value"
            )
        else:
            self._height = height

        if age < 0:
            self._age_days: int = 10
            print(
                f"{self._name}: Error, age can't be negative, "
                "assigning default value"
            )
        else:
            self._age_days = age

    def show(self) -> None:
        print(
            f"{self._name}: {round(self._height, 1)}cm, "
            f"{self._age_days} days old"
        )

    def grow(self) -> None:
        self._height += ft_len(self._name) / 5

    def age(self) -> None:
        self._age_days += 1

    def set_height(self, new_height: float) -> None:
        if new_height >= 0:
            self._height = new_height
            print(f"Height updated: {self._height:g}cm")
        else:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")

    def set_age(self, new_age: int) -> None:
        if new_age >= 0:
            self._age_days = new_age
            print(f"Age updated: {self._age_days} days")
        else:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age_days


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose: Plant = Plant("Rose", 15.0, 10)
    print("Plant created:", end=" ")
    rose.show()
    print("")
    rose.set_height(25.0)
    rose.set_age(30)
    print("")
    rose.set_height(-25.0)
    rose.set_age(-30)
    print("")
    print("Current state:", end=" ")
    rose.show()
