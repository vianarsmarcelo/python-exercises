'''
It creates horizontal rows of "-" that increase and decrease in an infinite loop.
'''

import time


while True:
    for i in range(1, 10):
        #print('i = ' + str(i))
        print((i * i) * '-')
        time.sleep(0.1)
    for i in range(10, 1, -1):
        #print('i = ' + str(i))
        print((i * i) * '-')
        time.sleep(0.1)
