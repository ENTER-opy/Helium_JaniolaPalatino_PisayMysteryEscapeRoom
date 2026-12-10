
from escape_puzzle import EscapePuzzle


class CodeVault(EscapePuzzle):
    def __init__(self):
        super().__init__("Final Security Lock", "5152")

    def display_puzzle(self):
        print("\n===== FINAL SECURITY LOCK =====")
        print("Combine the following clues:")
        print("1. Number of letters in the decoded")
        print("   message from Puzzle 1.")
        print("2. Original security code from Puzzle 2.")
        print("3. Number of puzzles before this vault.")
        print("Enter the final four-digit code.")

    def check_answer(self, user_answer):
        user_answer = user_answer.strip()

        if self.get_status():
            print("The vault has already been unlocked.")
            return True

        if self.is_locked_out():
            print("You are locked out of the vault.")
            return False

        if len(user_answer) != 4 or not user_answer.isdigit():
            self.record_attempt()
            print("Please enter exactly 4 digits.")
        elif self.is_correct(user_answer):
            print("Correct! The final security lock is unlocked.")
            print("Congratulations! You escaped the Pisay Mystery Room!")
            return True
        else:
            print("Incorrect security code.")

        if self.is_locked_out():
            print("You have used all 3 attempts. Vault locked.")

        return False
