""" Prompts the user to choose a number within a range and display list items.

Validates the user's integer input against the length of the list and prints
the selected number of elements formatted as a comma-separated string.
"""

import logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

def print_chosen_items(number_of_items):
    logging.disable(logging.CRITICAL)
    logging.debug(f'type of number_of_items = {type(number_of_items)}')

    selected_items_text = ''

    for i in range(number_of_items):
        selected_items_text += spam[i]
        logging.debug(f'number_of_items: {number_of_items}')
        logging.debug(f'i: {i}')
        logging.debug(f'spam[{i}] = {spam[i]}')
        logging.debug(f'selected_items_text: {selected_items_text}')

        if i == number_of_items - 2:
            selected_items_text += ' and '
        elif i < number_of_items - 2:
            selected_items_text += ', '

    if number_of_items == 0:
        print('You chose number 0, so the list is empty!')
    else:
        print(selected_items_text)

spam = ['apples', 'bananas', 'tofu', 'cats']

while True:
    try:
        chosen_number = int(input(f'Choose a number between 0 and {len(spam)}: '))
        if chosen_number <0 or chosen_number > len(spam):
            print(f"You didn't choose a number between 0 and {len(spam)}")
            continue
        break
    except ValueError:
        print(f"It's not an integer number between 0 and {len(spam)}.")

print_chosen_items(chosen_number)

