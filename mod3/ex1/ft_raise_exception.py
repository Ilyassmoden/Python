def input_temperature(temp_str : str) -> int:
    
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===\n")
    for vall in ("25","abc"):
        print(f"Input data is '{vall}'")
        try:
            temp = input_temperature(vall)
            if temp < 0:
                print("Caught input_temperature error:" 
                      "-50°C is too cold for plants (min 0°C)")
            elif temp > 40:
                 print("Caught input_temperature error:"
                       " 100°C is too hot for plants (max 40°C)")
        except ValueError as error:
            print(f"Caught input_temperature error :{error}\n")
        else:
            print(f"Temperature is now {temp}°C\n")

    print("All tests completed program didn't crash!")


if __name__ == "__main__":
        test_temperature()