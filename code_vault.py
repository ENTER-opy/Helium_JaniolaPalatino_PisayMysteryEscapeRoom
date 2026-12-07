
from escape_puzzle import EscapePuzzle


class CodeVault(EscapePuzzle):
    def __init__(self):
        super().__init__("Final Security Lock", "5152")

    def display_puzzle(self):
        print("\n===== FINAL SECURITY LOCK =====")
        print("Enter the 4-digit security code.")
        print("\nClues:")
        print("1. The first digit is the number of fingers on one hand.")
        print("2. The second digit is the number of suns in our solar system.")
        print("3. The third digit is the same as the first digit.")
        print("4. The fourth digit is the number of days in a weekend.")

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

            if self.is_locked_out():
                print("You have used all 3 attempts. Vault locked.")

            return False

        if self.is_correct(user_answer):
            self.mark_solved()
            print("Correct! The final security lock is unlocked.")
            print("Congratulations! You escaped the Pisay Mystery Room!")
            return True
        else:
            self.record_attempt()
            print("Incorrect security code.")

            if self.is_locked_out():
                print("You have used all 3 attempts. Vault locked.")

            return False
