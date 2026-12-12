import random

fruit_list = [
    "apple", "banana", "pear", "peach", "pineapple", "cherry", "guava", "grapes",
    "coconut", "avocado", "pomegranate","fig", "apricot","strawberry", "blueberry","watermelon",
    "melon", "kiwi", "lime", "oranges"
]

print("FRUIT NAME GUESSING GAME".center(70))

secret_fruit = random.choice(fruit_list)
dash_num = ["-"] * len(secret_fruit)
guessed_letters = set()

if len(secret_fruit) <= 5:
    max_attempts = 10
elif len(secret_fruit) <= 10:
    max_attempts = 14
else:
    max_attempts = int(1.5 * len(secret_fruit))

hint_guess = len(secret_fruit) // 3

print(" ".join(dash_num))
print(f"Your total number of attempts are: {max_attempts}")
print(f"Your total number of hints available: {hint_guess}\nEnter 'hint' to use one.")

while max_attempts > 0:
    guess = input("\nEnter any letter (or 'hint'): ").strip().lower()

    if guess == "hint":
        if hint_guess <= 0:
            print("No hints remaining!")
            continue

        hint_trigger = input("Do you want a hint (y/n)? : ").strip().lower()
        if hint_trigger == "y":
            pos_input = input(f"Enter the position (1-{len(secret_fruit)}): ").strip()
            if not pos_input.isdigit():
                print("Please enter a valid number.")
                continue

            position_letter = int(pos_input)
            if position_letter < 1 or position_letter > len(secret_fruit):
                print(f"Position must be between 1 and {len(secret_fruit)}.")
                continue

            revealed_char = secret_fruit[position_letter - 1]
            dash_num[position_letter - 1] = revealed_char
            guessed_letters.add(revealed_char)
            hint_guess -= 1
            print(f"Letter at position {position_letter}: {revealed_char}")
            print(f"Remaining hints: {hint_guess}")
            print(" ".join(dash_num))

            if "-" not in dash_num:
                print("Congratulations, you have won the game 🎉")
                break
        else:
            print("Hint cancelled.")
        continue

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter (a-z) or 'hint'.")
        continue

    if guess in guessed_letters:
        print("⚠ You have already guessed this letter.")
        continue

    guessed_letters.add(guess)

    if guess in secret_fruit:
        for idx, letter in enumerate(secret_fruit):
            if letter == guess:
                dash_num[idx] = guess
        print("\nCorrect letter .😎")
    else:
        print("\nWrong letter. 😑")
        max_attempts -= 1

    print(" ".join(dash_num))
    print(f"Attempts left : {max_attempts}")

    if "-" not in dash_num:
        print("Congratulations, you have won the game 🎉")
        break
    if max_attempts <= 0:
        print(f"You have lost the game. 🥱 The word was '{secret_fruit}'.")
        break