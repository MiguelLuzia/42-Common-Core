#!/usr/bin/env python3

def ft_len(text: str) -> int:
    count: int = 0
    for character in text:
        count += 1
    return count


class Plant:
    class Statistics:
        def __init__(self) -> None:
            self.__grow_calls: int = 0
            self.__age_calls: int = 0
            self.__show_calls: int = 0

        def record_grow(self) -> None:
            self.__grow_calls += 1

        def record_age(self) -> None:
            self.__age_calls += 1

        def record_show(self) -> None:
            self.__show_calls += 1

        def display(self) -> None:
            print(
                f"Stats: {self.__grow_calls} grow, "
                f"{self.__age_calls} age, {self.__show_calls} show"
            )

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
        self.statistics: Plant.Statistics = Plant.Statistics()

    def show(self) -> None:
        self.statistics.record_show()
        print(
            f"{self._name}: {round(self._height, 1)}cm, "
            f"{self._age_days} days old"
        )

    def grow(self) -> None:
        self._height += ft_len(self._name) / 5
        self.statistics.record_grow()

    def age(self) -> None:
        self._age_days += 1
        self.statistics.record_age()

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

    @staticmethod
    def check_year_old(days: int) -> bool:
        return (days > 365)

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color: str = color
        self.has_bloomed: bool = False

    def bloom(self) -> None:
        self.has_bloomed = True
        # print(f"{self._name} is blooming beautifully!")

    def grow(self) -> None:
        self._height += 8
        self.statistics.record_grow()

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if (self.has_bloomed):
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Tree(Plant):
    class Statistics(Plant.Statistics):
        def __init__(self) -> None:
            super().__init__()
            self.__produce_shade_calls: int = 0

        def record_produce_shade(self) -> None:
            self.__produce_shade_calls += 1

        def display(self) -> None:
            super().display()
            print(f"{self.__produce_shade_calls} shade")

    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter: float = trunk_diameter
        self.statistics: Tree.Statistics = Tree.Statistics()

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produces a shade of "
              f"{self._height}cm long and {self.trunk_diameter}cm wide.")
        self.statistics.record_produce_shade()

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
        nutritional_value: float
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season: str = harvest_season
        self.nutritional_value: float = nutritional_value

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {round(self.nutritional_value)}")

    def grow(self) -> None:
        super().grow()
        self._height += 0.9
        self.nutritional_value += 0.5

    def age(self) -> None:
        super().age()
        self.nutritional_value += 0.5


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self.seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self.seeds += 42

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")

    def grow(self) -> None:
        self._height += 30
        self.statistics.record_grow()

    def age(self) -> None:
        self._age_days += 20
        self.statistics.record_age()


def display_statistics(plant: Plant) -> None:
    plant.statistics.display()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.check_year_old(30)}")
    print(f"Is 400 days more than a year? -> {Plant.check_year_old(400)}")

    print("\n=== Flower")
    rose: Flower = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[statistics for Rose]")
    display_statistics(rose)

    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    print("[statistics for Rose]")
    display_statistics(rose)

    print("\n=== Tree")
    oak: Tree = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[statistics for Oak]")
    display_statistics(oak)

    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    display_statistics(oak)

    print("\n=== Seed")
    sunflower: Seed = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    print("[statistics for Sunflower]")
    display_statistics(sunflower)

    print("\n=== Anonymous")
    anonymous: Plant = Plant.anonymous()
    anonymous.show()
    print("[statistics for Unknown plant]")
    display_statistics(anonymous)
