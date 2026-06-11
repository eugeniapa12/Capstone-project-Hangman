import random

word_list = [
    "elephant", "giraffe", "penguin", "crocodile", "flamingo",
    "cheetah", "gorilla", "dolphin", "kangaroo", "chameleon",
    "leopard", "hamster", "hedgehog", "octopus", "parrot",
    "jaguar", "vulture", "ostrich", "platypus", "salamander",
    "armadillo", "chimpanzee", "tiger", "seal", "wolf"
]

diagram = [
    """
 ------
 |    |
 |
 |
 |
 |
 |
 |
 |
----------
""",
    """
 ------
 |    |
 |    O
 |
 |
 |
 |
 |
 |
----------
""",
    """
 ------
 |    |
 |    O
 |   -+-
 |  /
 |   
 |   
 |   
 |   
----------
""",
    """
 ------
 |    |
 |    O
 |   -+-/
 |  /
 |   
 |   
 |   
 |   
----------
""",
    """
 ------
 |    |
 |    O
 |   -+-/
 |  / |
 |   
 |   
 |   
 |   
----------
""",
    """
 ------
 |    |
 |    O
 |   -+-/
 |  / |
 |    |
 |   | 
 |   | 
 |   
----------
""",
    """
 ------
 |    |
 |    O
 |   -+-/
 |  / |
 |    |
 |   | |
 |   | |
 |  
----------
"""]

answer = random.choice(word_list)

guessed_letters = []
lives = 6

print("Welcome to Hangman: Category is animal!")
print("You have", lives, "lives.")
print("This word has " + str(len(answer)) + " letters.")

while True:
    print(diagram[6 - lives])
    display = ""
    for letter in answer:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print(display)
    print("Guessed letters:", guessed_letters)
    print("Lives left:", lives)

    if "_" not in display:
        print("You won! The word is:", answer)
        break

    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("Try again... You've already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in answer:
        print("Nice, that letter is in the word!")
    else:
        lives -= 1
        print("Wrong letter! Lives left:", lives)

    if lives == 0:
        print(diagram[6])
        print("Game over! The word is:", answer)
        break
