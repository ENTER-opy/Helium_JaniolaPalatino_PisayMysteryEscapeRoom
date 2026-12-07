class LogicPuzzle(EscapePuzzle):
    def __init__(self, puzzle_name, answer):
        super().__init__(puzzle_name, answer)

    def displaypuzzle(self):
        encrypted = (self.__answer * 3)+12
        user_answer = input(f"===== LOGIC CONSOLE =====\n\nA security code is multiplied by 3,\nthen increased by 12.\nThe result is {encrypted}.\n\nWhat is the original security code?")
        self.check_answer(user_answer)

    def check_answer(self, user_answer):
        try:
            if self.getstatus == True:
                transkey = str.maketrans("", "", " ")
                new_text = user_answer.translate(transkey)
                new_text = int(new_text)
            if new_text == self.__answer:
                self.mark_solved
            else:
                self.record_attempt
        except ValueError:
            print("Please input a valid number")
            displaypuzzle()
        except TypeError:
            print("Please input a real integer")
            displaypuzzle()
