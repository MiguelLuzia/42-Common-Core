def printing(n, m):
    print(f"Day {m - n}")
    if (n > 0):
        printing(n - 1, m)


def ft_count_harvest_recursive():
    n = int(input("Days until harvest: "))
    printing(n - 1, n)
    print("Harvest time!")
