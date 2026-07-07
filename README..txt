# Hangman Game (Python)

## Overview

This is a simple command-line **Hangman Game** developed using Python. The game randomly selects a word from a predefined list, and the player must guess the word one letter at a time. The player has a limited number of incorrect guesses before the game ends.

## Features

* Randomly selects a word from a predefined list.
* Displays hidden letters using underscores (`_`).
* Accepts one letter as input from the player.
* Validates user input to ensure only a single alphabetic character is entered.
* Prevents duplicate guesses.
* Tracks correctly guessed letters.
* Counts incorrect guesses and limits them to six attempts.
* Displays a win message when the player guesses the entire word.
* Reveals the correct word if the player loses.

## How the Program Works

1. **Word Selection**

   * The program imports the `random` module.
   * A secret word is randomly selected from a list of predefined words.

2. **Game Initialization**

   * An empty list stores the guessed letters.
   * The incorrect guess counter starts at zero.
   * The player is allowed a maximum of six incorrect guesses.

3. **Game Loop**

   * The program continuously displays the current state of the word.
   * Correctly guessed letters are shown, while unknown letters appear as underscores.
   * The remaining number of incorrect guesses is displayed.
   * Previously guessed letters are also shown.

4. **User Input**

   * The player enters one letter.
   * The program checks whether:

     * The input is a single alphabetic character.
     * The letter has not already been guessed.

5. **Guess Evaluation**

   * If the guessed letter exists in the secret word, it is added to the displayed word.
   * Otherwise, the incorrect guess counter increases.

6. **Game End**

   * If all letters are guessed correctly, the player wins.
   * If six incorrect guesses are reached, the player loses and the secret word is revealed.

## Concepts Used

* Python Lists
* Loops (`while` and `for`)
* Conditional Statements (`if`, `else`)
* User Input (`input()`)
* String Manipulation
* Random Module (`random.choice()`)
* Input Validation

## Sample Output

```
Word: _ _ _ _ _ _
Incorrect guesses left: 6
Guessed letters: None

Guess a letter: a
Good guess!

Word: _ a _ _ _ a _
Incorrect guesses left: 6
Guessed letters: a
```

## Learning Outcomes

This project helps beginners understand:

* Basic Python programming
* Loop control
* Conditional logic
* List operations
* String handling
* User interaction in console applications
* Building simple game logic
