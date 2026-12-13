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
    hint_count     : int

    @classmethod
    def genattributes (cls) :
        return cls (guessed_word = input("enter guessed letter"), display_word = "-"* len(reference_hint), hint_count = len(reference_hint)/2)


class Hangman:
    def __init__(self):
        attempts    : int
        game_status : bool

reference_hint = WordIn.generate()

