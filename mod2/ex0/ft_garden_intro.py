#!/usr/bin/env python3
def main() -> None:  # type hint
    name: str = "Rose"
    height_cm: int = 25
    age_days: int = 30
    print("===Welcome to My Garden ===")
    print(f"Plant: {name}")
    print(f"Height: {height_cm} cm")
    print(f"Age: {age_days} days")
    print("\n=== End of Program ===")


if __name__ == "__main__":  # directly_variable
    main()
