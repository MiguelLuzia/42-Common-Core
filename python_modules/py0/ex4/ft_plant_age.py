def ft_plant_age() -> None:
    n = int(input("Enter plant age in days: "))
    if (n > 60):
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")
