
from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault


# Create the puzzle objects in order
puzzle_one = CipherPuzzle()
puzzle_two = LogicPuzzle()
puzzle_three = CodeVault()

escape_puzzles = [
    puzzle_one,
    puzzle_two,
    puzzle_three
]


def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle

    return None


def run_puzzle(puzzle):
    if puzzle is None:
        print("There are no more puzzles to solve.")
        return False

    if puzzle.get_status():
        print("This puzzle has already been solved.")
        return True

    if puzzle.is_locked_out():
        print("This puzzle is locked.")
        return False

    puzzle.display_puzzle()

    user_answer = input("\nEnter your answer: ")

    result = puzzle.check_answer(user_answer)

    if not result:
        attempts = puzzle.get_attempts()
        remaining = 3 - attempts

        print(f"Incorrect attempts: {attempts}/3")
        print(f"Attempts remaining: {remaining}")

        if puzzle.is_locked_out():
            print("SECURITY WARNING: This puzzle is now permanently locked!")

    return result


def view_progress():
    print("\n===== GAME PROGRESS =====")

    solved_count = 0
    blocked = False

    for puzzle in escape_puzzles:
        if puzzle.get_status():
            status = "SOLVED"
            solved_count += 1

        elif blocked:
            status = "LOCKED"

        elif puzzle.is_locked_out():
            status = "SECURITY LOCKED"
            blocked = True

        else:
            status = "AVAILABLE"
            blocked = True

        print(f"{puzzle.puzzle_name}: {status}")

    print(f"\nPuzzles solved: {solved_count}/{len(escape_puzzles)}")

    if solved_count == len(escape_puzzles):
        print("Congratulations! You completed the escape room!")


def view_attempts():
    print("\n===== PUZZLE ATTEMPTS =====")

    total_attempts = 0

    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        total_attempts += attempts

        print(f"{puzzle.puzzle_name}: {attempts} attempt(s)")

    print(f"Total incorrect attempts: {total_attempts}")


def solve_current_puzzle():
    puzzle = get_current_puzzle()

    if puzzle is None:
        print("\n====================================")
        print("       ESCAPE SUCCESSFUL!")
        print("You have unlocked the laboratory!")
        print("====================================")
        return True

    if puzzle.is_locked_out():
        print("\nSECURITY WARNING: This puzzle is locked.")
        print("You cannot continue to the next puzzle.")
        return False

    print(f"\nCurrent puzzle: {puzzle.puzzle_name}")

    result = run_puzzle(puzzle)

    if result:
        next_puzzle = get_current_puzzle()

        if next_puzzle is None:
            print("\n====================================")
            print("       ESCAPE SUCCESSFUL!")
            print("You have unlocked the laboratory!")
            print("====================================")
        else:
            print(f"\nNext puzzle is now available: {next_puzzle.puzzle_name}")

    return result
