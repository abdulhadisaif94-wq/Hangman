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
        self.word        : str  = WordIn.generate()
        self.attempts    : int  = len(self.word.secret_word)*3
        self.hint        : int  = int(len(self.word.secret_word)//2)  
        self.game_status : bool = True  

    def add_letter():
            guessed_letter = input ("Enter any letter").lower()
            guessed_word = guessed_letter.split(",")
            


game = Hangman()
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

    def add_letter(self):

        if self.game_status == False:
            print ("Game is over!")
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

        if "-" not in self.output.display_word:
            self.game_status = False
            print ("Congratulations you won!")

        elif self.attempts == 0 :
            self.game_status = False
            print ("You lost!")

        else:
            pass

# --------------------------------------------- GAME IMPLEMENTATION ------------------------------------------------
game = Hangman()
while game.game_status == True:
    game.add_letter()
