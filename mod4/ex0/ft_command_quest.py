import sys


def main() -> None:
    print("Command Quest")
    print(f"Program name: {sys.argv[0]}")
    if len(sys.argv) < 1:
        print("No argement provided!")
    else:
        for ar in range(1, len(sys.argv)):
            print(f"Arguments {ar}: {sys.argv[ar]}")
    print(f"Total arguments: {len(sys.argv)}")


if __name__ == "__main__":
    main()
