def printing(n: int, m: int) -> None:
    print(f"Day {m - n}")
    if (n > 0):
        printing(n - 1, m)


def ft_count_harvest_recursive() -> None:
    n = int(input("Days until harvest: "))
    if (n > 0):
        printing(n - 1, n)
    print("Harvest time!")
