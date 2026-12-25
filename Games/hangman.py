import random

#The Start Header of Game
print("===== WELCOME TO HANGMAN GAME =====")

# List of random Words
word=[
    "Mountain",    "Python",  "Galaxy",    "Elephant",    "Keyboard",    "Telescope",    "Chocolate",
    "Adventure",    "Lighthouse",  "Dinosaur",    "Labyrinth",   "Renaissance",    "Constellation",
    "Archaeology",    "Phenomenon",  "Quarantine",    "Kaleidoscope",    "Bureaucracy",    "Onomatopoeia",
    "Eccentricity"
]
word_list=[
    "apple", "chair", "bread", "tiger", "house", "water", "smile", "piano", "cloud", "plant", "table", "river", "happy", "mouse",  "grape", "light",  "phone", "clock", "beach", "horse", "lemon", "shirt", "dream", "brush", "stone", "flower", "school", "pencil", "monkey", "garden"
]

# Game f(x)
def game():
    # Storing the guessed letter
    guessed=[]

    # tries left
    i=6

    print(f"The Length of Word: {len(pick)}  Tries: {i}")

    # Hangman Diagram
    # Head
    def hang():
        print(" +---+")
        print(" |   |")
        print(" O   |")
        print("     |")
        print("     |")
        print("     |")
        print("=======")

    # Body
    def hang_2():
        print(" +---+")
        print(" |   |")
        print(" O   |")
        print(" |   |")
        print("     |")
        print("     |")
        print("=======")

    # Left arm
    def hang_3():
        print(" +---+")
        print(" |   |")
        print(" O   |")
        print("/|   |")
        print("     |")
        print("     |")
        print("=======")

    # Right arm
    def hang_4():
        print(" +---+")
        print(" |   |")
        print(" O   |")
        print("/|\\  |")
        print("     |")
        print("     |")
        print("=======")

    # Left Leg
    def hang_5():
        print(" +---+")
        print(" |   |")
        print(" O   |")
        print("/|\\  |")
        print("/    |")
        print("     |")
        print("=======")

    # Right Leg (The main is hanged)
    def hang_6():
        print(" +---+")
        print(" |   |")
        print(" O   |")
        print("/|\\  |")
        print("/ \\  |")
        print("     |")
        print("=======")

    while(i>0):

        # Show the word with guessed letters
        print()
        for letter in pick:
            if (letter in guessed):
                print(letter,end=" ")
            else:
                print("_",end=" ")
        print()

        # number of Tries left
        print(f"Tries: {i}")

        # Input from user
        guess=input("Guess the letter: ").lower()

        # Avoiding the errors
        # Rejecting Numbers & more than 1 characters
        if((len(guess)!=1 or not guess.isalpha())):
            print("Enter only single letter")
            continue
        
        # Rejecting Empty Input & White-Space
        elif(guess==" " or guess==""):
            print("Avoid Empty Inputs & White-Space.\nEnter only single letter")
            continue

        if(guess in guessed):
            print("You already guessed that")
            continue
        guessed.append(guess)

        # If correct letter is picked
        if guess in pick:
            print("Right GUESS")

        # if letter picked is incorrect
        else:
            print("Beta, tum se na ho payega")
            if(i==6):
                hang()

            elif(i==5):
                hang_2()

            elif(i==4):
                hang_3()

            elif(i==3):
                hang_4()

            elif(i==2):
                hang_5()
                print("Don't let him die")

            elif(i==1):
                hang_6()
            i-=1

        # Winning Condition
        if all(letter in guessed for letter in pick):
            print("\nYou Won")
            print(f"Word: {pick}")
            exit()

        # Lost Condition
        elif(i==0):
            print("\nYou Lost\nTry Again!")
            print(f"The correct word was {pick}")

print("1. Easy?\n2. Hard??")
try:
    choose=int(input("Mode: "))
    if(choose>2):
        print("enter correct value")
        exit()
    elif(choose<1):
        print("enter correct value")
        exit()
        
except ValueError:
    print("enter correct value")
    exit()

if(choose==1):
    # Pick any random shuffled word
    pick=random.choice(word_list).lower()
    game()
elif(choose==2):
    pick=random.choice(word).lower()
    game()

