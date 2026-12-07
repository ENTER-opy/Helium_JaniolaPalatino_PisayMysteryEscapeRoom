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

    def is_correct(self , user_answer):
        if user_answer == self.__answer:
            self.mark_solved()
        else:
            self.record_attempt()
        
    def mark_solved(self):
        self.get_status = True
        return self.__solved

    def record_attempt(self):
        record = self.get_attempts()
        record = record + 1
        self.__attempts = record

    def is_locked_out(self):
        while self.get_status == False:
            if self.get_attempts == 3:
                return True

    @abstractmethod
    def display_puzzle():
        pass

    @abstractmethod
    def check_answer(user_answer):
        pass

