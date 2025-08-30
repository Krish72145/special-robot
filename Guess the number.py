#GUESS THE NUMBER
import random
num =  random.randint(1,10)
num1 = int(input('Guess a number between 1 and 10:'))
while num1!=num:
    if num1>num:
        print('Too high')
        num1 = int(input('Guess a number between 1 and 10:'))
    elif num1<num:
        print('Too low')
        num1 = int(input('Guess a number between 1 and 10:'))
print('Yay! You guessed it right.')