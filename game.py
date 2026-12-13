from pydantic import BaseModel
import secrets
from fruitlist import fruits

class WordIn (BaseModel):
    secret_word : str 

    @classmethod
    def generate(cls):
        return cls (secret_word = secrets.choice(fruits))

class WordOut (WordIn):
    guessed_word   : str
    attempts       : int
    display_word   : str
    game_progress  : bool


