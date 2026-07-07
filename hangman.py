import random

words = ["python", "hangman", "editor", "coding", "library"]
secret_word = random.choice(words)
guessed_letters = []
incorrect_guesses = 0
max_incorrect = 6

while incorrect_guesses < max_incorrect:
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word.strip())
    print("Incorrect guesses left:", max_incorrect - incorrect_guesses)
    print("Guessed letters:", " ".join(guessed_letters) if guessed_letters else "None")

    if "_" not in display_word:
        print("You win! The word was:", secret_word)
        break

    guess = input("Guess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess not in secret_word:
        incorrect_guesses += 1
        print("Wrong guess!")
    else:
        print("Good guess!")

if incorrect_guesses == max_incorrect:
    print("\nYou lost! The word was:", secret_word)