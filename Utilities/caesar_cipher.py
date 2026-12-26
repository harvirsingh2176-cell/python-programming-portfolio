# CAESAR CIPHER Program

# Encryption
def encryption():
    # Converting & Storing that message into individual letter elements in a list 
    letter_list=list(user)

    i=0
    while(i<len(letter_list)):
        # Converting the element of list into ascii Number
        ascii_val=(ord(letter_list[i]))

        #Converting only Alphabets
        if((ascii_val>=97 and ascii_val<=122) or (ascii_val>=65 and ascii_val<=90)):

            # Condition For Z and z
            if((ord(letter_list[i])==90) or (ord(letter_list[i])==122)):
                ascii_val-=27

            # Condition For Y and y
            elif((ascii_val==89) or (ascii_val==121)):
                ascii_val-=25
                
        else:
            ascii_val-=2

        # Shifting the value of Ascii Value by 2
        ascii_val_en=ascii_val+2

        # Printing the encrypted values
        print(chr(ascii_val_en),end="")
        i+=1

# Decryption
def decryption():
    letter_list=list(user)

    # Contains the dencrypted letters
    ascii_den_list=[]
    letter_den_list=[]

    j=0
    while(j<len(letter_list)):

        ascii_val=ord(letter_list[j])
        
        # Accepting only the Alphabets
        if((ascii_val>=97 and ascii_val<=122) or (ascii_val>=65 and ascii_val<=90)):
            
            # Decrypting for Z,z
            if((ord(letter_list[j])==65) or (ord(letter_list[j])==97)):
                ascii_val=ascii_val+27

            # Decrypting for Y,y
            elif((ascii_val==66) or (ascii_val==98)):
                ascii_val=ascii_val+25
        else:
            ascii_val+=2

        ascii_den_list.append(ascii_val)
        # Dencrypting the values
        # Shifting the values back by 2
        ascii_val_den=( ascii_val - 2 )

        # Storing the dencrypted letters into list
        letter_den_list.append(chr(ascii_val_den))
        j+=1

    # converting the list into string again
    org_message="".join(letter_den_list)

    # Printing the original message again
    print(f"\n{org_message}")

while True:
    #Message from the user
    user=input("\nEnter your message:\n")
    print("1. Encrypt the Message.\n2. Dencrypt the Message\n3. Exit")

    # Picking the Value
    try:
        go=int(input("Choose: "))
    except ValueError:
        print("ENter Correct Values")
        continue

    if(go==1):
        encryption()
    elif(go==2):
        decryption()
    elif(go==3):
        print("Thanks for using!!")
        break
    else:
        print("ENter Correct Values")
        continue