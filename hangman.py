# HANGMAN GAME (CONSOLE)

import random


# HANGMAN STAGES
HANGMAN = [
"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
"""
]


# READ WORD FROM FILE
def loads_words():
    with open("words.txt", "r") as file:
        words = file.read().splitlines()
        return words

# CHOOSE DIFFICULTY
def choose_difficulty():
    print("\n Choose difficulty:")
    print("1. Easy(8 attempts)")
    print("2. Medium(6 attempts)")
    print("3. Hard(4 attempts)")

    choice = input("Enter 1, 2 or 3:")
    if choice == "1":
        return 8
    elif choice == "2":
        return 6
    else:
        return 4
    
# GAME FUNCTION 
def play_game():
    words = loads_words()
    secret_word = random.choice(words).lower()

    attempts = choose_difficulty()
    display = ["_" for letter in range(len(secret_word))]
    guessed_letters_list = []

    while attempts > 0 and "_" in display:

        print(HANGMAN[len(HANGMAN) - attempts -1])
        print("Word:", " ".join(display))
        print("Used letters:", ", ".join(guessed_letters_list))
        print(f"Attempts remaining: {attempts}\n")

        letter = input("Enter a letter: ").strip().lower()

        if len(letter) != 1 or not letter.isalpha():
            print("Enter only ONE valid letter.\n")
            continue

        if letter in guessed_letters_list:
            print("You already tried that letter.\n")
            continue

        guessed_letters_list.append(letter)

        if letter in secret_word:
            for index in range(len(secret_word)):
                if secret_word[index] == letter:
                    display[index] = letter
            print("Good job !!\n")
        else:
            attempts -= 1
            print("Wrong letter")

    # END OF GAME
    if "_" not in display:
        print("Congratulations! you guessed:", secret_word)
    else:
        print(HANGMAN[-1])
        print("You lost! The word was:", secret_word)

# REPLAY FUNCTION
def main():
    print("+--------------------------------+")
    print("|    WELCOME TO HANGMAN GAME     |")
    print("+--------------------------------+")  

    while True:
        play_game()
        replay = input("\n Do you want to play again? (yes/no):").lower()
        if replay != "yes":
            print("Thanks for playing! Bye")
            break

# START GAME 
if __name__ == "__main__":
    main()