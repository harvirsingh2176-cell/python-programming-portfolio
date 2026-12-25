# Importing Modules
from random import randint

# Generating Random Number
bot=randint(1,100)

# Initializing count with 0
count=0

# Name of Players
player_1=input("Enter The Name of Your name: ")
player_2=input("Enter The Name of Your Friend's name: ")

# Infinite While LOOP 
while True:

    # Accepting the Number from User & Avoiding incorrect values
    try:
        user=int(input("n = "))
        if(user>100):
            print("Keep Your Numbers between Range 1-100")
    except ValueError:
        print("Enter Correct Value")
        continue

    # counting the number of times loop ran
    count=count+1

    # If CORRECT Number FOUND!!
    if(bot==user):
        m=1
        break

    # Otherwise Skip the Number
    else:
        continue

# Checking the Candidate
if(m==1):

    # IF Candidate 2 WON
    if(count%2==0):
        print(f"{player_2} Won!!")

    # IF Candidate 1 WON
    elif(count%2!=0):
        print(f"{player_1} Won!!")
