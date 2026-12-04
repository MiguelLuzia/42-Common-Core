def ft_count_harvest_recursive(n):
    if (n == 0):
        n = int(input("Days until harvest: "))
    i = 1
    while (n >= i):
        print(f"Day {i}")
        i += 1
    print("Harvest time!")
