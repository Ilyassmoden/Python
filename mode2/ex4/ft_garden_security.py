#!/usr/bin/env python3


class Plant:
    _name: str
    _height: float
    _age: int

    def __init__(self, name: str, height: float, age: int) -> None:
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
            print(f"Height updated: {self.get_height()}cm")

    def set_age(self, num: int) -> None:
        if num < 0:
            print(f"{self._name}: Error, Age can't be negative")
            print("Age update rejected")
        else:
            self._age = num
            print(f"Age updated: {self.get_age()} Days")

    def get_age(self) -> int:
        return self._age

    def get_height(self) -> float:
        return self._height

    def show(self) -> None:
        print(f"{self._name}: {self.get_height():.1f}cm, "
              f"{self.get_age()} Days old")


def main() -> None:
    print("=== Garden Security System ===")

    plant: Plant = Plant("Rose", 15.0, 10)
    plant.show()

    plant.set_height(25.0)
    plant.set_age(30)

    plant.set_height(-10.0)
    plant.set_age(-5)

    plant.show()


if __name__ == "__main__":
    main()