def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        1/0
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        ""+9


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    for i in range(5):
        Error_mesaage = ["Caught ValueError: ",
                         "Caught ZeroDivisionError: ",
                         "Caught FileNotFoundError:", "Caught TypeError: ",]
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
        except (ValueError, ZeroDivisionError,
                TypeError, FileNotFoundError) as error:
            print(Error_mesaage[i], error)
        else:
            print("Operation completed successfully\n")
    print("All error types tested successfully!")


if __name__ == "__main__":

    test_error_types()
