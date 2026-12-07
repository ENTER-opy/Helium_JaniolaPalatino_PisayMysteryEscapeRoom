# Pisay Mystery Escape Room

## About the Project

Our project is a text-based escape room game made in Python. The player has to solve three puzzles to escape the room. Each puzzle has a different challenge, and all of them need to be solved to unlock the final vault.

We made this game to practice using OOP in Python and to make something interactive instead of just writing code for simple exercises.

## How to Run the Game

1. Make sure Python is installed.
2. Clone or download this repository.
3. Open the project folder.
4. Open the terminal in the folder.
5. Run the game using:

```bash
python main.py
```

## How to Play

After running the game, a menu will show up. You can choose from the following:

- **View Progress** – See which puzzles you have solved.
- **Solve Current Puzzle** – Answer the puzzle you are currently on.
- **View Attempts** – Check how many tries you have used.
- **Exit** – Quit the game.

The puzzles have to be solved in this order:

1. **Cipher Terminal** – Decode the secret message.
2. **Logic Console** – Find the original number using the given math problem.
3. **Final Security Lock** – Figure out the four-digit code using the clues.

You only get three tries for each puzzle, so make sure to check your answers. Once all three puzzles are solved, you win the game.

## OOP Concepts Used

### Encapsulation
The answer, solved status, and attempts are private in the `EscapePuzzle` class. This keeps the important puzzle information from being directly changed outside the class.

### Inheritance
The `CipherPuzzle`, `LogicPuzzle`, and `CodeVault` classes inherit from `EscapePuzzle`. They share some features but each has its own puzzle.

### Abstraction
The `EscapePuzzle` class is an abstract class. It sets the methods that the other puzzle classes need to have, such as `display_puzzle()` and `check_answer()`.

### Polymorphism
The puzzle classes have their own versions of `display_puzzle()` and `check_answer()`. They use the same method names, but the methods do different things for each puzzle.

## Project Files

| File | Description |
|---|---|
| `escape_puzzle.py` | The parent class for the puzzles. |
| `cipher_puzzle.py` | The code for the cipher puzzle. |
| `logic_puzzle.py` | The code for the logic puzzle. |
| `code_vault.py` | The code for the final vault puzzle. |
| `game_system.py` | Manages the puzzles and tracks progress and attempts. |
| `main.py` | Runs the main menu. |

## Developer Contributions

- **Janiola (Student 1):** Worked on the parent class, cipher puzzle, and logic puzzle.
- **Palatino (Student 2):** Worked on the final vault puzzle, game system, and main menu, including progress and attempt tracking.

## Technologies Used

- Python
- Git
- GitHub
