# Reciept - Generator

# Importing the modules
import decimal
import datetime
import os

# Welcome Note
print("===============")
print("   WELCOME")
print("===============")

# price list
grand_total = decimal.Decimal("0.00")

file_name=datetime.datetime.now().strftime("Receipt_%Y_%m_%d_%H%M%S")

def error_fix():
    os.makedirs("receipts_txt_files", exist_ok=True)

# Creating a file
try:

    with open (f"receipts_txt_files/{file_name}.txt","x") as f:
        f.write(f"{'Product':<15}{'Rate':>10}{'Quantity':>12}{'Total':>12}\n")

except FileNotFoundError:
    error_fix()

# Infinite Input
while True:

    # name of the product
    name=input("Name of Product:\n")

    # Empty Enter to end
    if(not name.strip()):

        # Adding the total
        try:

            with open (f"receipts_txt_files/{file_name}.txt","a") as f:
                f.write(f"\n{'Grand Total:':<37}{grand_total:>12.2f}\n")

        except FileNotFoundError:
            error_fix()

        # Displaying the result
        try:

            with open (f"receipts_txt_files/{file_name}.txt","r") as f:
                data=f.read()
                print(data)

        except FileNotFoundError:
            error_fix()

        # End to the loop
        break

    # Repeating until the user enters the correct Value
    while True:
    # Avoiding the InvalidOperation Error
        try:
            # Quantity of Product
            quantity=decimal.Decimal(input(f"Quantity of {name}:\n"))
        
            if(quantity<=0):
                print("Enter correct value")
                continue

            # Rate of Product
            rate=decimal.Decimal(input(f"Rate of {name}:\n"))
            
            if(rate<=0):
                print("Enter correct value")
                continue
        
        except decimal.InvalidOperation:
            print("Enter correct value")
            continue

        break

    # Total Price of Product
    price=rate*quantity

    # Storing the Total Price of Product in the list
    grand_total+=price

    # Appending the result in the text file:
    try:

        with open (f"receipts_txt_files/{file_name}.txt","a") as f:
            f.write(f"{name:<15}{rate:>10}{quantity:>12}{price:>12}\n")

    except FileNotFoundError:
        error_fix()

    # Jumping a Line in Console
    print()