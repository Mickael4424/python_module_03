import sys
from typing import Dict, List


def main() -> None:
    if len(sys.argv) < 2:
        print("No arguments. Write at least one item "
              "and quantities as arguments. Ex: potion:5 sword:1")
        return
    inventory: Dict[str, int] = {}
    for arg in sys.argv[1:]:
        try:
            item, quantity = arg.split(":")
            inventory[item] = int(quantity)
        except ValueError:
            print(f"Invalid argument format '{arg}'."
                  f" Expected format: item:quantity")
            return
    if not inventory:
        print("No valid items found.")
        return

    # === print inventory ===
    print("=== Inventory System Analysis ===")

    # print total items
    total_items: int = sum(inventory.values())
    print(f"Total items in inventory: {total_items}")

    # print number of unique items types
    print(f"Unique item types: {len(inventory)}")

    # === print current inventory ===
    print("\n=== Current Inventory ===")
    for item, quantity in inventory.items():
        percentage: float = (quantity / total_items) * 100
        units = "units" if quantity >= 2 else "unit"
        print(f"{item}: {quantity} {units} ({percentage:.1f}%)")

    # === print inventory statistics ===
    print("\n=== Inventory Statistics ===")

    # print the most abundant value
    most_abundant_item: str = max(inventory, key=lambda x: inventory[x])
    most_abundant_quantity: int = inventory[most_abundant_item]
    unit_text: str = "unit" if most_abundant_quantity == 1 else "units"
    print(f"Most abundant: {most_abundant_item}"
          f" ({most_abundant_quantity} {unit_text})")

    # print the least abundant value
    least_abundant_item: str = min(inventory, key=lambda x: inventory[x])
    least_abundant_quantity: int = inventory[least_abundant_item]
    unit_text: str = "unit" if least_abundant_quantity == 1 else "units"
    print(f"Least abundant: {least_abundant_item}"
          f" ({least_abundant_quantity} {unit_text})")

    # === print item categories ===
    print("\n=== Item Categories ===")

    stats_items: Dict[str, Dict[str, int]] = {
        "moderate": {most_abundant_item: most_abundant_quantity},
        "scarce": {item: quantity for item, quantity in inventory.items()
                   if item != most_abundant_item}
    }

    # print moderate
    print(f"Moderate: {stats_items['moderate']}")

    # print the others items
    print(f"Scarce: {stats_items['scarce']}")

    # === management suggestions ===
    print("\n=== Management Suggestions ===")

    # print restock needed
    items_to_restock: List[str] = [item for item, quantity in inventory.items()
                                   if quantity <= 1]
    if items_to_restock:
        restock_str: str = "Restock needed: " + ",".join(items_to_restock)
        print(restock_str)
    else:
        print("Restock needed: None")

    # === print dictionary properties demo ===
    print("\n=== Dictionary Properties Demo ===")

    # print dictionary keys
    keys_str: str = ", ".join(inventory.keys())
    print(f"Dictionary keys: {keys_str}")

    # print dictionary values
    values_str: str = ", ".join(str(quantity)
                                for quantity in inventory.values())
    print(f"Dictionary values: {values_str}")

    # print sample lookup
    sample: str = 'sword'
    if inventory.get(sample):
        print(f"Sample lookup - '{sample}' in inventory: True")
    else:
        print(f"Sample lookup - '{sample}' in inventory: False")


if __name__ == "__main__":
    main()
