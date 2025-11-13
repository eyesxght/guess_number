
from random import randint

number = randint(1, 100)
print('Guess a number from 1 to 100')

while True: 
    try:
        guess = input('print a number: ')
        
       
        if guess == "":
            print('bro, just pick a number...')
            continue
            
        guess = int(guess)
        
        if guess > number:
            print('Your number is greater than the one you guessed.')
        elif guess < number:
            print('Your number is less than the one you guessed.')
        else:
            break
            
    except ValueError:
        print('Seriously? Enter a NUMBER!')

print('Excellent intuition! You guessed the number:)')