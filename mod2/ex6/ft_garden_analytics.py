#!/usr/bin/env python3

class Plant:
    class Statistical:  # Nested class
        _name: str

        def __init__(self, name: str) -> None:
            self._name: str = name
            self._count_age: int = 0
            self._count_grow: int = 0
            self._count_show: int = 0

        def show(self) -> None:
            self._count_show += 1

        def grow(self) -> None:
            self._count_grow += 1

        def age(self) -> None:
            self._count_age += 1

        def get_age_count(self) -> int:
            return self._count_age

        def get_grow_count(self) -> int:
            return self._count_grow

        def get_show_count(self) -> int:
            return self._count_show

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._height: float = 0.0
        self._age: int = 0
        self._stats: Plant.Statistical = self.Statistical(name)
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
              f"{self.get_age()} Days old")
        self._stats.show()

    def grow(self) -> None:
        self._height += 8
        self._stats.grow()

    def age(self) -> None:
        self._age += 1
        self._stats.age()

    def view_detail(self) -> None:
        print(f"Stats: {self._stats.get_grow_count()} "
              f"grow, {self._stats.get_age_count()} age, "
              f"{self._stats.get_show_count()} show")

    @staticmethod
    def is_more_than_year(_age: int) -> bool:
        return _age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown", 0.0, 0)


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color: str = color
        self.bloomed: bool = False

    def bloom(self) -> None:
        self.bloomed = True

    def show(self) -> None:
        super().show()
        print("Color:", self.color)
        self.is_bloom()

    def is_bloom(self) -> None:
        if self.bloomed is False:
            print(f"{self._name} has not bloomed yet")
        else:
            print(f"{self._name} is blooming beautifully!")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter: float = trunk_diameter
        self.shade: int = 0

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produces a shade of "
              f"{self._height}cm long and {self.trunk_diameter}cm wide.")
        self.shade += 1

    def view_detail(self) -> None:
        super().view_detail()
        print(f"{self.shade} Shade")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self.seed: int = 0

    def show(self) -> None:
        super().show()
        print("Seeds:", self.seed)

    def bloom(self) -> None:
        super().bloom()
        self.seed = 42
# polymorphism


def display_plant_stats(plant: Plant) -> None:
    plant.view_detail()


def main() -> None:
    print("=== Garden statistics ===")
    print("=== check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_more_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_more_than_year(400)}")

    print("=== Flower")
    rose: Flower = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[statistics for Rose]")
    rose.view_detail()
    print("[asking the rose to  grow and bloom]")
    rose.bloom()
    rose.grow()
    rose.show()
    print("[statistics for Rose]")
    display_plant_stats(rose)

    print("\n=== Tree")
    tree: Tree = Tree("Oak", 200.0, 365, 5.0)
    tree.show()
    print("[statistics for Oak]")
    tree.view_detail()
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    print("[statistics for Oak]")
    display_plant_stats(tree)

    print("\n=== Seed ")
    sunflower: Seed = Seed("Sunflower", 80.0, 45, "Yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    print("[statistics for Sunflower]")
    display_plant_stats(sunflower)

    print("\n=== Anonymous")
    anonymous: Plant = Plant.anonymous()
    anonymous.show()
    print("[statistics for Unknown Plant]")
    display_plant_stats(anonymous)


if __name__ == "__main__":
    main()
