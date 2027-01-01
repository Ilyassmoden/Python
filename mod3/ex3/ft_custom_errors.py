class GardenError(Exception):
    def __init__(self, message="Garden error occurred"):
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message="Unknown plant error"):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message="Unknown water error"):
        super().__init__(message)


def check_plant() -> None:
    raise PlantError("The tomato plant is wilting!")


def check_water() -> None:
    raise WaterError("Not enough water in the tank!")


def main() -> None:
    print("=== Custom Garden Errors Demo ===")
    print("\nTesting PlantError...")
    try:
        check_plant()
    except PlantError as error:
        print("Caught PlantError:", error)
    print("\nTesting WaterError...")
    try:
        check_water()
    except WaterError as error:
        print("Caught WaterError:", error)
    print("\nTesting catching all garden errors...")
    for func in [check_plant,  check_water]:
        try:
            func()
        except GardenError as error:
            print("Caught GardenError:", error)

    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    main()
