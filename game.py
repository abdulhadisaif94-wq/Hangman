
from pydantic import BaseModel
import secrets
from fruitlist import fruits

class WordIn (BaseModel):
    secret_word : str 

    @classmethod
    def generate(cls):
        return cls (secret_word = secrets.choice(fruits))

class WordOut (BaseModel):
    guessed_word   : list [str]
    display_word   : list [str]

    @classmethod
    def genattributes (cls,word) :
         return cls (guessed_word = [] ,display_word = list("-"* len(word.secret_word)))


class Hangman:
    def __init__(self):
        self.word        : WordIn  = WordIn.generate()
        self.attempts    : int     = len(self.word.secret_word)*3
        self.hint        : int     = int(len(self.word.secret_word)//2)  
        self.game_status : bool    = True  
        self.output                = WordOut.genattributes(self.word)

    def check_win(self):    
        if "-" not in self.output.display_word:
            self.game_status = False
            print("Congratulations you won!")

    def check_loss(self):
        if self.attempts <= 0:
            self.game_status = False
            print("You lost!")

    def add_letter(self):

        if not self.game_status:
            print("Game is over!")
            return

        guessed_letter = input ("Enter any letter").lower()

        if not guessed_letter or len(guessed_letter)!= 1 or guessed_letter in self.output.guessed_word or not guessed_letter.isalpha():
            print ("Invalid input")
            return

        self.output.guessed_word.append (guessed_letter)
        
        if guessed_letter in self.word.secret_word:
            for index,letter in enumerate (self.word.secret_word):
                if letter == guessed_letter:
                    self.output.display_word[index] = guessed_letter
        else:
            self.attempts -= 1

        print (f"Attempts left : {self.attempts}")
        print ("Word","".join(self.output.display_word))
        print ("Guessed so far",",".join(self.output.guessed_word) )

        self.check_win()
        self.check_loss()

    def use_hint (self):

        if not self.game_status:
            print("Game is over!")
            return
        
        if self.game_status == True and self.hint > 0 :
            positions = [
                index
                for index ,letter in enumerate(self.output.display_word)
                if letter == "-"
            ]
            if not positions:
                print ("No hidden letters remaining")
                return

            position = secrets.choice (positions)
            self.output.display_word [position] = self.word.secret_word [position]
            self.hint -= 1

            print ("Word","".join (self.output.display_word))
            print (f"Hint Remaining : {self.hint}")
        else:
            print ("No hints available.")

        self.check_win()
        self.check_loss()
        
# --------------------------------------------- GAME IMPLEMENTATION ------------------------------------------------
game = Hangman()
while game.game_status == True:
    game.add_letter()
    