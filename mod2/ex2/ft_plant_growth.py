#!/usr/bin/env python3


class Plant:
    name: str
    height: float
    Age: int

    def __init__(self, name: str, height: float, Age: int) -> None:
        self.name = name
        self.height = height
        self.Age = Age

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.Age} Days old")

    def grow(self) -> None:
        self.height += 0.8

    def age(self) -> None:
        self.Age += 1


def main() -> None:
    print("=== Garden Plant Growth ===")
    plant_1: Plant = Plant("maticha", 25.0, 1)
    initial_height: float = plant_1.height
    plant_1.show()

    day: int
    for day in range(1, 8):
        plant_1.grow()
        plant_1.age()
        print(f"=== Day {day} ===")
        plant_1.show()

    total_growth: float = plant_1.height - initial_height
    print(f"Growth this week: {total_growth:.1f}cm")


if __name__ == "__main__":
    main()