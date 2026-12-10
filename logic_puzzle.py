
from escape_puzzle import EscapePuzzle


class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Logic Console", "15")

    def display_puzzle(self):
        print("===== LOGIC CONSOLE =====")
        print("\nA security code is multiplied by 3,")
        print("then increased by 12.")
        print("The result is 57.")
        print("\nWhat is the original security code?")

    def check_answer(self, user_answer):
        user_answer = user_answer.strip()

        if self.is_correct(user_answer):
            print("Correct! The logic puzzle has been solved.")
            return True
        else:
            print("Incorrect answer.")
            return False
