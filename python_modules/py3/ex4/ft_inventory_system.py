#!/usr/bin/env python3

import sys


class InvalidParameter(Exception):
    def __init__(self, message: str = "Error - invalid parameter") -> None:
        super().__init__(message)


class RedundantItem(Exception):
    def __init__(self, message: str = "Redundant item") -> None:
        super().__init__(message)


class InvalidQuantity(Exception):
    def __init__(self, message: str = "Error - invalid quantity") -> None:
        super().__init__(message)


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")

    inventory = {}
    item_list: list[str] = []

    for item in sys.argv[1:]:
        try:
            new_item = list(item.split(":"))
            if (len(new_item) != 2 or new_item[0] == ''):
                raise InvalidParameter
            # inventory[new_item[0]] = int(new_item[1])

            if (new_item[0] in inventory):
                raise RedundantItem

            quant = int(new_item[1])
            if (quant < 0):
                raise InvalidQuantity

            inventory.update({new_item[0]: quant})

            item_name = new_item[0]
            item_list = item_list + [item_name]
        except InvalidParameter as e:
            print(f"{e} '{item}'")
        except ValueError as e:
            print(
                f"Quantity error for '{new_item[0]}': {e}"
                )
        except RedundantItem as e:
            print(
                f"{e} '{new_item[0]}' - discarding"
            )
        except InvalidQuantity as e:
            print(
                f"{e} for item '{new_item[0]}': {quant}"
            )

    print(f"Got inventory: {inventory}")
    print(f"Item list: {item_list}")

    total_q = sum(inventory.values())
    print(f"Total quantity of the {len(item_list)} items: {total_q}")

    if (total_q != 0):
        for item in inventory:
            percentage = round((inventory[item] / total_q) * 100, 1)
            print(
                f"Item {item} represents {percentage}%"
            )
    else:
        print("Error - could not display item percentage")

    if (total_q != 0 and len(item_list) != 0):
        max_q = item_list[0]
        min_q = item_list[0]

        for item in inventory:
            if (inventory[item] > inventory[max_q]):
                max_q = item
            if (inventory[item] < inventory[min_q]):
                min_q = item

        print(
            f"Item most abundant: {max_q} with quantity {inventory[max_q]}"
            )

        print(
            f"Item least abundant: {min_q} with quantity {inventory[min_q]}"
            )
    else:
        print("Error - could not display least and most abundant items")

    inventory.update({'magic_item': 1})
    print(f"Updated inventory: {inventory}")
