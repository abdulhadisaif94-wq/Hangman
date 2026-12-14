from pydantic import BaseModel
import secrets
from fruitlist import fruits

class WordIn (BaseModel):
    secret_word : str 

    @classmethod
    def generate(cls):
        return cls (secret_word = secrets.choice(fruits))

class WordOut (BaseModel):
    guessed_word   : str
    display_word   : list [str]

    @classmethod
    def genattributes (cls) :
        return cls (display_word = list("-"* len(reference.secret_word)))


class Hangman:
    attempts    : int
    game_status : bool

    @classmethod
    def game_progression (cls) :
        attempts    = int (len(reference.secret_word)*3)
        if secret_word == guesses_word:
            game_status = False
        else:
            game_status = True
        return cls (attempts, game_status)

reference = WordIn.generate()

