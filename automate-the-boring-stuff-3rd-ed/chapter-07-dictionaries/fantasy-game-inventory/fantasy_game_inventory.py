"""
An exercise to practice dictionaries and structuring data
from chapter 7 of 'Automate the Boring Stuff with Python', 3rd ed.
"""

import logging


logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
logging.disable(logging.CRITICAL)  # comment out to see the debug logs

inventory = {'rope': 1, 'torch': 6, 'gold coin': 42, 'dagger': 1, 'arrow': 12}
dragon_loot = ['gold coin', 'dagger', 'gold coin', 'gold coin', 'ruby']


def display_inventory(my_inventory):
    total_items = 0
    for item, quantity in my_inventory.items():
        print(quantity, item)
        total_items += quantity
    print(f"Total number of items: {total_items}")


def add_to_inventory(inventory, added_items):
    for loot_item in added_items:
        logging.debug(f"BEFORE ADDING ITEM - loot_item: {loot_item} - quantity: {inventory.get(loot_item, 0)}")
        inventory[loot_item] = inventory.get(loot_item, 0) + 1
        logging.debug(f"AFTER ADDING ITEM - loot_item: {loot_item} - quantity: {inventory[loot_item]}")
    return inventory


print('Inventory before the loot:')
display_inventory(inventory)
add_to_inventory(inventory, dragon_loot)
print('\nInventory after adding the loot items:')
display_inventory(inventory)
