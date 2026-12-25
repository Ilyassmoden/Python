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
        print(f"{self.name}: {self.height}cm, {self.age} Days Old")


def main() -> None:
    list_name: list[str] = ["Rose", "Sunflower", "Cactus"]
    list_height: list[float] = [25.0, 80.0, 15.0]
    list_age: list[int] = [30, 45, 120]
    print("=== Garden Plant registry === ")

    rose: Plant = Plant(list_name[0], list_height[0], list_age[0])
    rose.show()
    sunflower: Plant = Plant(list_name[1], list_height[1], list_age[1])
    sunflower.show()
    cactus: Plant = Plant(list_name[2], list_height[2], list_age[2])
    cactus.show()


if __name__ == "__main__":
    main()