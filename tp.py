##def cutomer_details():
##    print("Enter your name and mobile number:")
##    name=input("name:")
##    number=int(input("Number"))
##    print(f"Hello {name} ")
##
##def food_menu():
##    
##    print("\nKindly select the menu:")
##    print("1. Pizza 249")
##    print("2. Sandwich 149")
##    print("3. Burger 199")
##    print("4. Dosa 29")
##    print("5. Samosa 14")
##    print("6. order Done")
##
##
##def order:
##    cutomer_details()
##    
##    food = []   # list to store selected food
##
##    while True:
##        food_menu()
##        choice = int(input("Enter your choice: "))
##
##        if choice == 1:
##            print("You selected Pizza 🍕")
##            food.append("Pizza")
##        elif choice == 2:
##            print("You selected Sandwich 🥪")
##            food.append("Sandwich")
##        elif choice == 3:
##            print("You selected Burger 🍔")
##            food.append("Burger")
##        elif choice == 4:
##            print("You selected Dosa 🥞")
##            food.append("Dosa")
##        elif choice == 5:
##            print("You selected Samosa 🥟")
##            food.append("Samosa")
##        elif choice == 6:
##            print("\nOrder completed. Thank you!")
##            break
##        else:
##            print("Invalid choice, try again!")
##
##    print("\nYour Order List:")
##    for item in food:
##        print("-", item)
##
##
##order()


def customer_details():
    print("Enter your name and mobile number:")
    name = input("Name: ")
    number = input("Mobile Number: ")
    print(f"\nHello {name}! Welcome 😊")
    return name


def food_menu():
    print("\nKindly select the menu:")
    print("1. Pizza     - 249")
    print("2. Sandwich  - 149")
    print("3. Burger    - 199")
    print("4. Dosa      - 29")
    print("5. Samosa    - 14")
    print("6. Order Done")


def order():
    customer_details()

    # Food prices stored in dictionary
    menu = {
        1: ("Pizza", 249),
        2: ("Sandwich", 149),
        3: ("Burger", 199),
        4: ("Dosa", 29),
        5: ("Samosa", 14)
    }

    food = []   # store ordered items
    total = 0   # total bill amount

    while True:
        food_menu()
        choice = int(input("Enter your choice: "))

        if choice in menu:
            item, price = menu[choice]
            print(f"You selected {item}")
            food.append((item, price))
            total += price

        elif choice == 6:
            print("\nOrder completed!")
            break

        else:
            print("Invalid choice, try again!")

    bill(food, total)


def bill(food, total):
    print("\n--------- BILL ---------")
    for item, price in food:
        print(f"{item:<10} : ₹{price}")
    print("------------------------")
    print(f"Total Amount : ₹{total}")
    print("Thank you! Visit again 😊")


# Start program
order()

