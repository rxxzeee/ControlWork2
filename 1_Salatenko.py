import os


def main() -> None:
    var_name = "LASTNAME"
    value = os.getenv(var_name)

    if value is None:
        print(f"Змінна середовища {var_name} відсутня.")
    else:
        print(f"Значення змінної {var_name}: {value}")


if __name__ == "__main__":
    main()

