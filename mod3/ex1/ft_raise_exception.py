def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    if temp < 0:
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)\n")
    elif temp > 40:
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)\n")

    return temp


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===\n")
    for vall in ("25", "abc", "100", "-50"):
        print(f"Input data is '{vall}'")
        try:
            temp = input_temperature(vall)
        except ValueError as error:
            print(f"Caught input_temperature error: {error}\n")
        else:
            print(f"Temperature is now {temp}°C\n")

    print("All tests completed program didn't crash!")


if __name__ == "__main__":
    test_temperature()
