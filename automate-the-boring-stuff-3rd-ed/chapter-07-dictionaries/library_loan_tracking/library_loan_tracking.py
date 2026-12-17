"""
Exercise: Library Loan Tracking

You are building a small system for a neighborhood library. Each borrowed book goes into a list,
and you need to count how many times each book has been borrowed.

Write a program that:

ok 1. Starts with an empty dictionary called loans.
ok 2. Processes the list of loans below, counting how many times each book was borrowed,
using .get() or setdefault() — without raising a KeyError.
ok 3. Prints the dictionary using pprint.pprint().
ok 4. Prints how many different titles were borrowed (use .keys() or len()).
ok 5. Prints the total number of loans by adding up the values (use .values()).
ok 6. Uses a loop over .items() to print one line per title in the format Title: N loan(s).
"""

import pprint


loans = {}

borrowed_books = [
    'Dom Casmurro', 'Dom Casmurro', 'The Slum',
    'Dom Casmurro', 'The Posthumous Memoirs of Brás Cubas', 'The Slum',
    'The Hour of the Star',
]


def update_loan_counts(borrowed_titles): #task 2
    for book in borrowed_titles:
        loans[book]= loans.get(book, 0) + 1


def print_loan_counts(loan_counts): #task 3
    pprint.pprint(loan_counts)


def print_distinct_title_count(loan_counts): #task 4
    distinct_count = len(loan_counts.keys())
    print(f"Distinct titles: {distinct_count}")


def print_total_loans(loan_counts): #task 5
    quantity = 0
    for borrowing_times in loan_counts.values():
        quantity += borrowing_times
    print(f"Total loans: {quantity}")


def print_loans_by_title(loan_counts): #task 6
    for title, borrowed_times in loan_counts.items():
        print(f"{title}: {borrowed_times} loan(s)")


update_loan_counts(borrowed_books)   #  task 2
print_loan_counts(loans)             #  task 3
print_distinct_title_count(loans)    #  task 4
print_total_loans(loans)             #  task 5
print_loans_by_title(loans)          #  task 6
