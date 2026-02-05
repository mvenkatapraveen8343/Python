import random

def guess_the_jumbled_word():
    words = ['PYTHON', 'BANANA', 'WINDOWS', 'LAPTOP', 'GUITAR', 'COMPUTER', 'KEYBOARD',
             'WEATHER', 'GRAPES', 'HIGHWAY', 'SCOOTER', 'LANGUAGE', 'CONGRATULATIONS',
             'BALLOON', 'JOURNEY', 'MONSTER', 'FANTASY', 'PRINTER', 'KITCHEN', 'PICTURE',
             'CAPTURE', 'VILLAGE', 'PACKAGE', 'TROUBLE', 'BOTTLES', 'TEACHER', 'CIRCLES',
             'ANCHOR', 'ROCKET', 'ANIMALS', 'STATION', 'WILDLIFE', 'EQUATION', 'PYRAMIDS',
             'TRIANGLE', 'NOTEBOOK', 'VEGETABLES', 'NEWSPAPER', 'ADVENTURE', 'FRIENDSHIP']
    word = random.choice(words)
    jumbled = ''.join(random.sample(word, len(word)))

    attempts = 3
    print("Welcome to 'Guess the Jumbled Word'!")
    print("Unscramble the letters to find the correct word.")
    print(f"Jumbled word : {jumbled}")
    print(f"HINT : The First Letter is '{word[0]}'.")


    while attempts > 0:
        guess = input("Your guess : ").upper()
        if guess == word:
            print("Correct! You guessed the word!")
            break
        else:
            attempts -= 1
            print(f"Wrong! Attempts left : {attempts}")

    if attempts == 0:
        print(f"Out of attempts! The word was : {word}")

guess_the_jumbled_word()
