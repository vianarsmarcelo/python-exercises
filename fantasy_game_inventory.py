"""
An exercise to practice dictionaries and structuring data
from chapter 7 of 'Automate the Boring Stuff with Python', 3rd ed.
"""


inventory = {'rope': 1, 'torch': 6, 'gold coin': 42, 'dagger': 1, 'arrow': 12}


def display_inventory(my_inventory):
    total_items = 0
    print('Inventory:')
    for item, quantity in my_inventory.items():
        print(quantity, item)
        total_items += quantity
    print(f"Total number of items: {total_items}")


display_inventory(inventory)
