print ('Welcome to the Game!')
g = input('Guess the number between 1 and 10: ')
guess = int(g)
if guess == 5:
    print('Congratulations! You guessed the correct number.')
else:
    print('Sorry, that is not the correct number. The correct number was 5.')
    print('Better luck next time!')