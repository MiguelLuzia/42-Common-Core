#!/usr/bin/env python3

def ft_len(text: str) -> int:
    count: int = 0
    for character in text:
        count += 1
    return count


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.age_days: int = age

    def show(self) -> None:
        print(
            f"{self.name}: {round(self.height, 1)}cm, {self.age_days} days old"
            )

    def grow(self) -> None:
        self.height += ft_len(self.name) / 5

    def age(self) -> None:
        self.age_days += 1


if __name__ == "__main__":
    rose: Plant = Plant("Rose", 25.0, 30)
    oak: Plant = Plant("Oak", 200.0, 365)
    cactus: Plant = Plant("Cactus", 5.0, 90)
    sunflower: Plant = Plant("Sunflower", 80.0, 45)
    fern: Plant = Plant("Fern", 15.0, 120)

    print("=== Plant Factory Output ===")
    print("Created:", end=" ")
    rose.show()
    print("Created:", end=" ")
    oak.show()
    print("Created:", end=" ")
    cactus.show()
    print("Created:", end=" ")
    sunflower.show()
    print("Created:", end=" ")
    fern.show()
