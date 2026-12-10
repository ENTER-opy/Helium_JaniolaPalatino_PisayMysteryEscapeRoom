
from abc import abstractmethod, ABC


class EscapePuzzle(ABC):
    def __init__(self, puzzle_name, answer):
        self.puzzle_name = puzzle_name
        self.__answer = answer
        self.__solved = False
        self.__attempts = 0

    def get_status(self):
        return self.__solved

    def get_attempts(self):
        return self.__attempts

    def is_correct(self, user_answer):
        if self.__solved or self.is_locked_out():
            return False

        if user_answer == self.__answer:
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False

    def mark_solved(self):
        self.__solved = True
        return self.__solved

    def record_attempt(self):
        self.__attempts += 1

    def is_locked_out(self):
        return not self.__solved and self.__attempts >= 3

    @abstractmethod
    def display_puzzle(self):
        pass

    @abstractmethod
    def check_answer(self, user_answer):
        pass
