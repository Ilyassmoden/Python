class GardenError(Exception):
    def __init__(self, message="Garden error occurred"):
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message="Unkonwn plant error"):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message="Unknown water error"):
        super().__init__(message)


def check_plant():
    raise PlantError("The tomato plant is wilting!")


def check_water():
    raise WaterError("Not enough water in the tank!")


def water_plant(plant_name: str):

    if (plant_name != plant_name.capitalize()):
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")


def test_watering_system() -> None:
    print("=== Garden Watering System ===")
    print("\nTesting valid plants...")
    list_plant = ["Tomato", "Lettuce", "Carrots"]
    print("Opening watering system")
    try:
        for i in range(len(list_plant)):
            water_plant(list_plant[i])
            print(f"Watering {list_plant[i]}: [OK]")
    except PlantError as Error:
        print("Caught PlantError: ", Error)
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")

    print("\nTesting Invalid plants...")
    print("Opening watering system")
    list_plant = ["Tomato", "lettuce", "Carrots"]
    try:
        for i in range(len(list_plant)):
            water_plant(list_plant[i])
            print(f"Watering {list_plant[i]}: [OK]")
    except PlantError as Error:
        print("Caught PlantError: ", Error)
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")

    print("Cleanup always happens, even with errors!")


def main():
    test_watering_system()


if __name__ == "__main__":
    main()
