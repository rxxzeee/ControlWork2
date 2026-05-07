def print_array(arr, first_min_idx=None, second_min_idx=None):
    """Вивести масив в один рядок, мінімальні – із зірочкою."""
    parts = []
    for i, val in enumerate(arr):
        if i == first_min_idx or i == second_min_idx:
            parts.append(f"{val}*")
        else:
            parts.append(str(val))
    print(" ".join(parts))


def main():
    # Фіксований масив з 30 цілих чисел (без використання random)
    arr = [
        5, 3, -6, -8, 5, 0, 3, 1, -4, 1,
        3, -7, 9, 0, 6, 1, 8, 4, 4, -1,
        1, 12, 10, 16, 9, 1, 8, 9, 5, -5,
    ]

    n = len(arr)
    print(f"Масив {n} елементів:")
    print(" ".join(str(x) for x in arr))

    # Ввід p
    try:
        p = int(input("Введіть ціле число p: "))
    except ValueError:
        print("Помилка: потрібно ввести ціле число.")
        return

    # Кількість елементів, які будемо розглядати
    m = min(p, n) if p > 0 else 0

    if m == 0:
        print("Кількість елементів для розгляду дорівнює 0.")
        return

    sub = arr[:m]
    print(f"Масив {m} елементів:")

    # Знайдемо індекси двох мінімальних елементів у sub
    first_min_idx = 0
    for i in range(1, m):
        if sub[i] < sub[first_min_idx]:
            first_min_idx = i

    second_min_idx = None
    for i in range(m):
        if i == first_min_idx:
            continue
        if second_min_idx is None or sub[i] < sub[second_min_idx]:
            second_min_idx = i

    if second_min_idx is None:
        second_min_idx = first_min_idx

    # Виводимо підмасив з виділеними мінімальними
    print_array(sub, first_min_idx, second_min_idx)

    # Елементи між двома мінімальними
    left = min(first_min_idx, second_min_idx)
    right = max(first_min_idx, second_min_idx)

    if right - left <= 1:
        between = []
    else:
        between = sub[left + 1:right]

    print(f"{len(between)} елементів між мінімальними:")
    if between:
        print(" ".join(str(x) for x in between))


if __name__ == "__main__":
    main()

