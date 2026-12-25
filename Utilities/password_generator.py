# password generator
# Importing module
import random

# Avoiding ValueError
try:
    # Asking the user the number of times Numbers, Characters & special Characters is required in password

    numb=int(input("Number of Numbers:\n"))
    charachters=int(input("Number of Characters:\n"))
    sp_characters=int(input("Number of Special Characters:\n"))

    # Avoiding -ve Values
    if(numb<0 or charachters<0 or sp_characters<0):
        print("Enter Valid Input")
        exit()

except ValueError:
    print("Enter Valid Input")
    exit()

# Lists for storing the values
rnd_numb_list=[]
letters_list=[]
sp_letters_list=[]
password_list=[]

# Picking Random Numbers
for i in range (0,(numb)):
    rnd_numb=str(random.randint(1,9))
    rnd_numb_list.append(rnd_numb)

# Letter list
lttrs=[
    "a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","y","z","A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","Y","Z"
    ]

# Letter Shuffling
random.shuffle(lttrs)

# Picking a random Letter
for _ in range (0,charachters):
    letters=random.choice(lttrs)
    letters_list.append(letters)

# Picking a random Special Character
sp_lttrs=[
    "(","%","@","!","$","^","&","*","+","-","_","=",";","[","{","}","]","|",">","<",",","/","?"
    ]

# Special character Shuffling
random.shuffle(sp_lttrs)

# Picking a random Special Character
for _ in range (0,sp_characters):
    sp_letters=random.choice(sp_lttrs)
    sp_letters_list.append(sp_letters)

# Printing the Password
password_list = letters_list + sp_letters_list + rnd_numb_list

random.shuffle(password_list)

password = "".join(password_list)
print(password)
