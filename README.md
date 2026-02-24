# Hangman Game (Console Version)

## Description

This project is a **console-based Hangman game** written in Python.  
The player must guess a hidden word letter by letter before running out of attempts.

The game includes:

- ASCII Hangman drawing
- Multiple difficulty levels
- Words loaded from an external file
- Replay option

---

## Features

- ASCII Hangman stages
- Difficulty selection (Easy / Medium / Hard)
- Words loaded from a file (`words.txt`)
- Input validation (only one valid letter allowed)
- Prevents repeated letters
- Replay option after game ends

---

## Difficulty Levels

| Level  | Attempts |
| ------ | -------- |
| Easy   | 8        |
| Medium | 6        |
| Hard   | 4        |

---

## Project Structure

hangman-game/
│
├── hangman.py
├── words.txt
└── README.md

- `hangman.py` → Contains the game logic
- `words.txt` → Contains the list of possible secret words (one word per line)

---

## How It Works

1. The game loads words from `words.txt`
2. A random word is selected using `random.choice()`
3. The player selects a difficulty level
4. The game displays:
   - Current Hangman stage
   - Word progress (underscores)
   - Used letters
   - Remaining attempts
5. The game ends when:
   - The word is guessed
   - Attempts reach 0

---

## How to Run the Game

### Make sure Python is installed

Check your Python version:

```bash
python --version
```

### Run the program

```bash
python hangman.py
```

## Concepts Used

This project demonstrates the following Python concepts:

### Functions

- play_game()
- choose_difficulty()
- loads_words()
- main()

### Control Flow

- while loops
- if / elif / else conditions

### Data Structures

- Lists (for display and guessed letters)

### File Handling

- Reading from a text file using open()

### String Methods

- .lower()
- .strip()
- .isalpha()

- if **name** == "**main**" structure

## Possible Improvements

- Add score tracking
- Add timer
- Add colored terminal output
- Add word categories
- Add multiplayer mode
