class CipherPuzzle(EscapePuzzle):
    def __init__(self, puzzle_name, answer):
        super().__init__(puzzle_name, answer)


#source used: https://www.instructables.com/Caesar-Cipher-Program-in-Python/

    def displaypuzzle(self):
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        partialOne = alphabet[:1]
        partialTwo = alphabet[1:]
        newAlphabet = partialTwo + partialOne
        encrypted=""
        for message_index in range(0,len(self.__answer)):
            if self.__answer[message_index] == " ":
                encrypted+= " "
            for alphabet_index in range(0,len(newAlphabet)):
                if self.__answer[message_index] == alphabet[alphabet_index]:
                    encrypted+= newAlphabet[alphabet_index]

        user_answer=input(f"===== CIPHER TERMINAL ===== \n\nDecode the encrypted message:\n{encrypted}")
        self.check_answer(user_answer)
    
    def check_answer(self, user_answer):
        try:
            if self.getstatus == True:
                transkey = str.maketrans("", "", " ")
                new_text = user_answer.translate(transkey)
                new_text = new_text.upper()
        
            if new_text == self.__answer:
                self.mark_solved()
            else:
                self.record_attempt()
        except ValueError:
            print("Please input a valid number")
            displaypuzzle()
        except TypeError:
            print("Please input a real integer")
            displaypuzzle()
