#!/usr/bin/env python3


class Plant:
    name: str
    height: float
    age: int

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"Created: {self.name}: {self.height:.1f}cm, "
              f"{self.age} days old")


def main() -> None:
    list_name: list[str] = ["Rose", "Oak", "Cactus", "Sunflower", "Fern"]
    list_height: list[float] = [25.0, 200.0, 5.0, 80.0, 15.0]
    list_age: list[int] = [30, 356, 90, 45, 120]
    print("=== Plant Factory Output === ")

    i: int
    for i in range(5):
        plant: Plant = Plant(list_name[i], list_height[i], list_age[i])
        plant.show()


if __name__ == "__main__":
    main()
