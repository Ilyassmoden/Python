#!/usr/bin/env python3

# Inheritance
class Plant:
    _name: str
    _height: float
    _age: int

    def __init__(self, name: str, height: float, age: int) -> None:
        # initialization
        self._name = name
        self._height = 0.0
        self._age = 0
        if age < 0:
            self.set_age(age)
        else:
            self._age = age
        if height < 0:
            self.set_height(height)
        else:
            self._height = height

    def set_height(self, num: float) -> None:
        if num < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = num

    def set_age(self, num: int) -> None:
        if num < 0:
            print(f"{self._name}: Error, Age can't be negative")
            print("Age update rejected")
        else:
            self._age = num

    def get_age(self) -> int:
        return self._age

    def get_height(self) -> float:
        return self._height

    def show(self) -> None:
        print(f"{self._name}: {self.get_height():.1f}cm, "
              f"{self.get_age()} days old")

    def grow(self) -> None:
        self._height += 2.1

    def age(self) -> None:
        self._age += 1


class Flower(Plant):
    color: str
    bloomed: bool

    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.bloomed = False

    def bloom(self) -> None:
        self.bloomed = True

    def show(self) -> None:
        super().show()  # Overriding
        print("Color:", self.color)
        self.is_bloom()

    def is_bloom(self) -> None:
        if self.bloomed is False:
            print(f"{self._name} has not bloomed yet")
        else:
            print(f"{self._name} is blooming beautifully!")


class Tree(Plant):
    trunk_diameter: float

    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produces a shade of "
              f"{self._height}cm long and {self.trunk_diameter}cm wide.")


class Vegetable(Plant):
    harvest_season: int
    nutritional_value: int
    months: list[str]
    days_per_month: list[int]
    _last: int

    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: int,
        nutritional_value: int,
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value
        self.months = [
            "none",
            "January", "February", "March", "April",
            "May", "June", "July", "August",
            "September", "October", "November", "December"
        ]
        self.days_per_month = [
            0,
            31, 28, 31, 30, 31, 30,
            31, 31, 30, 31, 30, 31
        ]
        self._last = self.get_age()

    def show(self) -> None:
        super().show()
        print(f"Harvest season: "
              f"{self.months[self.harvest_season]}"
              f"\nNutritional value: {self.nutritional_value}")

    def make_grow_age(self) -> None:
        if (
            self.get_age() - self._last
            >= self.days_per_month[self.harvest_season]
        ):
            self.harvest_season += 1
            self._last = self.get_age()

        if self.harvest_season > 12:
            self.harvest_season = 1
        self.grow()
        self.age()

    def grow(self) -> None:
        super().grow()

    def age(self) -> None:
        super().age()
        self.nutritional_value += 1


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose: Flower = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("\n=== Tree")
    tree: Tree = Tree("Oak", 200.0, 365, 5.0)
    tree.show()
    print("[asking the oak to produce shade]")
    tree.produce_shade()

    print("\n=== Vegetable")
    vegetable: Vegetable = Vegetable("Tomato", 5.0, 10, 4, 0)
    vegetable.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        vegetable.make_grow_age()
    vegetable.show()


if __name__ == "__main__":
    main()
