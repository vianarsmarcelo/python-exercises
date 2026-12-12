'''A game in which you need to guess the side of a tossed coin.'''

import random
guess = ''
guess_int = 0

def prompt_user():
    global guess
    while guess not in ('heads', 'tails'):
        guess = input('> ')
        if guess not in ('heads', 'tails'):
            print('Not valid! Try again!')


def tails_to_0_heads_to_1():
    global guess_int
    if guess == 'heads':
        guess_int = 1
    else:
        guess_int = 0

print('Guess the coin toss! Enter heads or tails:')
prompt_user()
tails_to_0_heads_to_1()
toss = random.randint(0, 1)  # 0 is tails, 1 is heads
if toss == guess_int:
    print('You got it!')
else:
    print('Not a good guess! Try again!')
    guess = ''
    prompt_user()
    tails_to_0_heads_to_1()
    toss = random.randint(0, 1)  # 0 is tails, 1 is heads
    if toss == guess_int:
        print('You got it!')
    else:
        print('Nope. You are really bad at this game.')
