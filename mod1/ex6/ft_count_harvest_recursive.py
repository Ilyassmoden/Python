def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))
    if days < 0:
        return

    def count_days(day: int) -> int:
        if day == 0:
            return 0
        count_days(day - 1)
        print(f"Day {day}")
        return day

    count_days(days)
    print("Harvest time!")
