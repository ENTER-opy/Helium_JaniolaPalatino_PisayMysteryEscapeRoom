from escape_puzzle import EscapePuzzle


class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")

    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====")
        print("\nDecode the encrypted message:")
        print("QJTBZ")

    def check_answer(self, user_answer):
        user_answer = user_answer.strip().upper()

        if self.is_correct(user_answer):
            print("Correct! The cipher has been solved.")
            return True
        else:
            print("Incorrect answer.")
            return False