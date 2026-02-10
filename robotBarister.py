# EXERCISE
import sys
import time

print("Hello welcome to Izzy restaurant i am your robot waiter.")
time.sleep(1)

response = input("Would you like to look at our menu? Y/N: ").upper()
time.sleep(1)

if response == "Y":
    # Get user's name
    name = input("What is your name? ")
    time.sleep(1)
    
    # Ben check
    if name.lower() == "ben":
        print("You're not welcome here evil ben!")
        evil = input("Are you evil? ").lower()
        if evil == "yes":
            print("Get out of here evil ben")
            sys.exit()
        else:
            print("Oh, so you're one of those good bens, come in")
    
    print("Hello " + name + ", thank you for coming today.\n")
    
    menu = "salat, chicken, pizza, Meat burger"
    time.sleep(1)
    print(name + ", Can I take your order please? Here is what we are serving: " + menu)
    
    order = input()
    time.sleep(1)
    
    # Price assignment
    if order == "salat":
        price = 23
    elif order == "chicken":
        price = 19
    elif order == "pizza":
        price = 14
    elif order == "Meat burger":
        price = 10
    else:
        print("We don't have that, sorry!")
        sys.exit()
    
    print(order + "! Sounds good " + name + ". This will cost you " + str(price) + "$")
    time.sleep(1)
    
    numOfPlates = input("How many plates of " + order + " would you like? ")
    time.sleep(1)
    
    total = price * int(numOfPlates)
    total2 = total + 15  # Initialize total2

    # Handle extras
    extra_added = False
    if order == "chicken":
        extra = input("Do you want extra plantain with your chicken? Y/N : ").upper()
        if extra == "Y":
            total2 = total + 15  # Use total (int) not str(total)
            print(str(numOfPlates) + " plates of " + order + " that will cost you " + str(total2) + "$ with extra plantain.")
        else:
            print(str(numOfPlates) + " plates of " + order + " that will cost you " + str(total) + "$.")
    elif order == "Meat burger":
        extra = input("Do you want extra plantain with your Meat burger? Y/N : ").upper()
        if extra == "Y":
            total2 = total + 15  # Use total (int) not str(total)
            print(str(numOfPlates) + " plates of " + order + " that will cost you " + str(total2) + "$ with extra plantain.")
        else:
            print(str(numOfPlates) + " plates of " + order + " that will cost you " + str(total) + "$.")
    elif order == "pizza":
        extra = input("Do you want extra potato with your pizza? Y/N : ").upper()
        if extra == "Y":
            total2 = total + 10  # Changed from 15 to 10 based on your code, and fixed the math
            print(str(numOfPlates) + " plates of " + order + " that will cost you " + str(total2) + "$ with extra potato.")
        else:
            print(str(numOfPlates) + " plates of " + order + " that will cost you " + str(total) + "$.")
        time.sleep(1.5)
    else:
        print(str(numOfPlates) + " plates of " + order + " that will cost you " + str(total) + "$.")
    
    restrictions = input("Lastly, Please do you have any Dietary restrictions? If No (type'N') If Yes(type Y) : ").upper()
    if restrictions == "N":
        confirmation = input("Do you confirm your Order? Y/N : ").upper()
        if confirmation == "Y":
            print("Sounds good, we'll have that ready in a few moments." + " Thank you for eating with us " + name)
        else:
            print("Can you restart your order please")
    else:
        print("Tell us about your dietary restrictions so we can adjust it to your meal in the field below")
        client_restriction = input("").upper()  # FIXED: Added parentheses
        print("so " + str(numOfPlates) + " plates of " + order + ". Clients says " + client_restriction)  # FIXED: str(numOfPlates)
        
        confirmation = input("Do you confirm your Order? Y/N : ").upper()
        if confirmation == "Y":
            print("Sounds good, we'll have that ready in a few moments." + " Thank you for eating with us " + name)
        else:
            print("Can you restart your order please")
else:
    print("Okay, you can place your order when you are ready!")
    sys.exit()