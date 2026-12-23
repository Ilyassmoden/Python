def ft_water_reminder() -> None:
    if int(input("Days since last watering: ")) > 2:
        print("Water the plant!")
    else:
        print("Plants are fine.")
