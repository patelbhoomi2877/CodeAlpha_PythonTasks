import random

words = ["python", "program", "computer", "coding", "internet"]
word = random.choice(words)
guessed = []
wrong = 0
max_wrong = 6

while wrong < max_wrong:
    display = ""
    for ch in word:
        display += ch + " " if ch in guessed else "_ "
    print("\nWord:", display)

    if "_" not in display:
        print("You won! 🎉")
        break

    guess = input("Guess a letter: ").lower()
    if guess in guessed:
        print("Already guessed!")
    elif guess in word:
        guessed.append(guess)
        print("Correct!")
    else:
        guessed.append(guess)
        wrong += 1
        print(f"Wrong! Chances left: {max_wrong - wrong}")
else:
    print("Game over! Word was:", word)