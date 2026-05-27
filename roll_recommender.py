#CREATE Task Project
#Roll Recommender
#This code recommends sushi rolls for the user to buy based off of data from the Kura Sushi restaurant menu, then user can buy the rolls they chose.

#init
import pandas as pd #imports the pandas library into python to facilitate data analysis
import webbrowser #imports the webbrowser library into python so that any images in the dataset can be opened with the code

data = pd.read_csv("kura_sushi_menu.csv") #imports the sushi menu dataset into the code

name = data["Roll Name"].tolist() #array that has access to the column of the data set with all of the sushi names
pieces = data["Pieces"].tolist() #array that has access to the column of the data set with the number of pieces of sushi
calories = data["Calories"].tolist() #array that has access to the column of the data set with the amount of calories for each roll
rice = data["Rice"].tolist() #array that has access to the column of the data set that states if there is rice
seaweed = data["Seaweed"].tolist() #array that has access to the column of the data set that states if there is seaweed
vegetables = data["Vegetables Inside"].tolist() #array that has access to the column of the data set that says what vegetables the roll has inside
seafood = data["Seafood Inside"].tolist() #array that has access to the column of the data set that says what seafood the roll has inside
sauces = data["Sauces"].tolist() #array that has access to the column of the data set that says what sauces the roll has
toppings = data["Toppings"].tolist() #array that has access to the column of the data set that says what toppings the roll has
image = data["Image"].tolist() #array that has access to the column of the data set that has the image for each roll

recs = [] #The sushi roll recomendations for the user will be stored in this array
cart = [] #Any roll(s) the user adds to cart will be stored in this array
for i in range(10):
    name.append("a")
print(name)


#functions
def make_veg_list(veg): #Makes a list of recommendations for the user by using their input to filter the vegetable column of the dataset.
    for i in range(len(vegetables)): #Makes sure the code runs for every word in the vegetable column by looping it the number of words in the column.
        if veg in vegetables[i]: #Checks to see if the user input is found in the vegetable column.
            recs.append(name[i]) #If the input is found in the column, the code will add the roll corresponding with the vegetable into a new list called recs.
    print("Here are your recommended rolls:")
    print(recs) #The code will print the list with user recommendations.

def make_seafood_list(food_from_sea): #Makes a list of recommendations for the user by using their input to filter the seafood column of the dataset.
    for i in range(len(seafood)):
        if food_from_sea in seafood[i]:
            recs.append(name[i])
    print("Here are your recommended rolls:")
    print(recs)

def make_sauce_list(sauce): #Makes a list of recommendations for the user by using their input to filter the sauce column of the dataset.
    for i in range(len(sauces)):
        if sauce in sauces[i]:
            recs.append(name[i])
    print("Here are your recommended rolls:")
    print(recs)

def make_topping_list(topping): #Makes a list of recommendations for the user by using their input to filter the topping column of the dataset.
    for i in range(len(toppings)):
        if topping in toppings[i]:
            recs.append(name[i])
    print("Here are your recommended rolls:")
    print(recs)

def pick_roll(roll_choice): #This function allows the user to pick a roll and get a description and image of it from the database.
    for i in range(len(name)): #Makes sure the code runs for every word in the name column by looping it the number of words in the column.
        if roll_choice == name[i]: #Checks to see if the user input is found in the name column.
            print(data.loc[i]) #Prints the row of data corresponding with the roll_name proivded by the user.
            webbrowser.open(image[i]) #Opens the image from the data corresponding with the roll_name provided by the user.

def roll_to_cart(roll_for_cart): #This function allows the user to add their roll of choice into a new list called "cart."
    for i in range(len(name)): #Makes sure the code runs for every word in the name column by looping it the number of words in the column.
        if roll_for_cart == name[i]: #Checks to see if the user input is found in the name column.
            cart.append(name[i]) #If the input is found in the column, the code will add the roll corresponding with the vegetable into a new list called cart.
    print("Here is your cart:")
    print(cart) #Prints the new "cart" list.

def purchase_cart(): #Simulates the user purchasing their cart.
    print(f"You ordered {len(cart)} rolls.") #Tells the user how many rolls are in their cart by using the len() operator.
    print(f"You cart is: {cart}") #Shows the user what rolls are intheir cart.
    if len(cart) == 0:
        print("You didn't buy anything so your total is $0") #Prints the total amount the user's cart costs based on how many rolls are in it (0 rolls).
    elif len(cart) >= 1 and len(cart) <= 3:
        print("Your total is $20") #Prints the total amount the user's cart costs based on how many rolls are in it (1-3 rolls).
    elif len(cart) >= 4 and len(cart) <= 6:
        print("Your total is $40") #Prints the total amount the user's cart costs based on how many rolls are in it (4-6 rolls).
    elif len(cart) >= 7 and len(cart) <= 9:
        print("Your total is $60") #Prints the total amount the user's cart costs based on how many rolls are in it (7-9 rolls).
    elif len(cart) >= 10:
        print("Your total is $80") #Prints the total amount the user's cart costs based on how many rolls are in it (10+ rolls).

def roll_recommender(): #This is the main function of the code. It combines all of the previous functions into a usable interactive sushi menu.
    print("Hello! Welcome to the Kura Sushi interactive menu. Here, you can get a list of roll recommendations based on your answers to each question and purchase any rolls you add to cart.")
    while True:
        ingredient = input("What ingredient would you like to look for? (vegetables inside, seafood inside, sauces, toppings): ").lower() #takes input from user to determine which function will be used to give them roll recommendations
        if ingredient == "vegetables inside":
            user_input = input("What vegetable do you want inside your roll?: ") #takes input from user to determine what vegetable they want in their roll, this will be the pramater for the make_veg_list function
            make_veg_list(user_input)
            what_next = input("Would you like to pick a roll, go back to main menu, or quit? (roll,menu,quit): ") #takes input from user to determine what function will be used based on what they will want to do next in the menu
            if what_next == "roll":
                user_input = input("Which roll would you like to see a description and picture of?: ") #takes input from user to determine which roll they want to see an more info on, this will be the pramater for the pick_roll function
                pick_roll(user_input)
            elif what_next == "menu": #sends user back to the start of the while True loop, clears their recommendationa and cart arrays, simulates restarting and going back to the main menu
                recs.clear()
                cart.clear()
                continue
            elif what_next == "quit": #ends the code by breaking the while True loop
                print("Thank you for shopping!")
                break
            else: #restarts the code in case of an unexcpected input, sends the user back to the start of the while True loop and clears their recs and cart arrays
                print("Sorry, the computer was unable to process your input. Please try again.")
                recs.clear()
                cart.clear()
                continue
            what_next = input("Would you like to add a roll to cart, look at another roll, go back to main menu, or quit? (cart,roll,menu,quit): ") #takes input from user to determine what function will be used based on what they will want to do next in the menu
            if what_next == "cart":
                user_input = input("Which roll would you like to add to cart?: ") #takes input from user to determine which roll they want to add to cart, this will be the pramater for the roll_to_cart function
                roll_to_cart(user_input)
            elif what_next == "roll":
                user_input = input("Which roll would you like to see a description and picture of?: ") #takes input from user to determine which roll they want to see an more info on, this will be the pramater for the pick_roll function
                pick_roll(user_input)
            elif what_next == "menu": #sends user back to the start of the while True loop, clears their recommendationa and cart arrays, simulates restarting and going back to the main menu
                recs.clear()
                cart.clear()
                continue
            elif what_next == "quit": #ends the code by breaking the while True loop
                print("Thank you for shopping!")
                break
            else: #restarts the code in case of an unexcpected input, sends the user back to the start of the while True loop and clears their recs and cart arrays
                print("Sorry, the computer was unable to process your input. Please try again.")
                recs.clear()
                cart.clear()
                continue
            while True:
                what_next = input("Would you like to check out, add a roll to cart, look at a another roll, go back to main menu, or quit? (check out,cart,roll,menu,quit): ") #takes input from user to determine what function will be used based on what they will want to do next in the menu
                if what_next == "check out": #starts the check out process
                    purchase_cart()
                    check_out = input("Check out? (yes,no): ") #takes input from user to determine if they want to check out or not
                    if check_out == "yes": #simulates checking out and leaving by ending the code through exiting the while True loop
                        print("Enjoy!")
                        exit()
                    elif check_out == "no":
                        user_input = input("Would you like to go back to main menu, keep shopping with current cart, or quit? (menu,shopping,quit): ") #takes input from user to determine what function will be used based on what they will want to do next in the menu
                        if user_input == "menu": #sends user back to the start of the while True loop, clears their recommendationa and cart arrays, simulates restarting and going back to the main menu
                            recs.clear()
                            cart.clear()
                            break
                        elif user_input == "shopping": #takes user back to the start of the while true loop so they can keep shopping with their current cart and recommendations
                            continue
                        elif user_input == "quit": #ends the code by breaking the while True loop
                            print("Thank you for shopping!")
                            exit()
                        else: #restarts the code in case of an unexcpected input, sends the user back to the start of the while True loop and clears their recs and cart arrays
                            print("Sorry, the computer was unable to process your input. Please try again.")
                            continue
                elif what_next == "cart":
                    user_input = input("Which roll would you like to add to cart?: ") #takes input from user to determine which roll they want to add to cart, this will be the pramater for the roll_to_cart function
                    roll_to_cart(user_input)
                elif what_next == "roll":
                    user_input = input("Which roll would you like to see a description and picture of?: ") #takes input from user to determine which roll they want to see an more info on, this will be the pramater for the pick_roll function
                    pick_roll(user_input)
                elif what_next == "menu": #sends user back to the start of the while True loop, clears their recommendationa and cart arrays, simulates restarting and going back to the main menu
                    recs.clear()
                    cart.clear()
                    break
                elif what_next == "quit": #ends the code by breaking the while True loop
                    print("Thank you for shopping!")
                    exit()
                else: #restarts the code in case of an unexcpected input, sends the user back to the start of the while True loop and clears their recs and cart arrays
                    print("Sorry, the computer was unable to process your input. Please try again.")
                    continue
        elif ingredient == "seafood inside":
            user_input = input("What seafood do you want inside your roll?: ")
            make_seafood_list(user_input)
            what_next = input("Would you like to pick a roll, go back to main menu, or quit? (roll,menu,quit): ")
            if what_next == "roll":
                user_input = input("Which roll would you like to see a description and picture of?: ")
                pick_roll(user_input)
            elif what_next == "menu":
                recs.clear()
                cart.clear()
                continue
            elif what_next == "quit":
                print("Thank you for shopping!")
                break
            else:
                print("Sorry, the computer was unable to process your input. Please try again.")
                recs.clear()
                cart.clear()
                continue
            what_next = input("Would you like to add a roll to cart, look at another roll, go back to main menu, or quit? (cart,roll,menu,quit): ")
            if what_next == "cart":
                user_input = input("Which roll would you like to add to cart?: ")
                roll_to_cart(user_input)
            elif what_next == "roll":
                user_input = input("Which roll would you like to see a description and picture of?: ")
                pick_roll(user_input)
            elif what_next == "menu":
                recs.clear()
                cart.clear()
                continue
            elif what_next == "quit":
                print("Thank you for shopping!")
                break
            else:
                print("Sorry, the computer was unable to process your input. Please try again.")
                recs.clear()
                cart.clear()
                continue
            while True:
                what_next = input("Would you like to check out, add a roll to cart, look at a another roll, go back to main menu, or quit? (check out,cart,roll,menu,quit): ")
                if what_next == "check out":
                    purchase_cart()
                    check_out = input("Check out? (yes,no): ")
                    if check_out == "yes":
                        print("Enjoy!")
                        exit()
                    elif check_out == "no":
                        user_input = input("Would you like to go back to main menu, keep shopping with current cart, or quit? (menu,shopping,quit): ")
                        if user_input == "menu":
                            recs.clear()
                            cart.clear()
                            break
                        elif user_input == "shopping":
                            continue
                        elif user_input == "quit":
                            print("Thank you for shopping!")
                            exit()
                        else:
                            print("Sorry, the computer was unable to process your input. Please try again.")
                            continue
                elif what_next == "cart":
                    user_input = input("Which roll would you like to add to cart?: ")
                    roll_to_cart(user_input)
                elif what_next == "roll":
                    user_input = input("Which roll would you like to see a description and picture of?: ")
                    pick_roll(user_input)
                elif what_next == "menu":
                    recs.clear()
                    cart.clear()
                    break
                elif what_next == "quit":
                    print("Thank you for shopping!")
                    exit()
                else:
                    print("Sorry, the computer was unable to process your input. Please try again.")
                    continue
        if ingredient == "sauces":
            user_input = input("What sauce do you want inside your roll?: ")
            make_sauce_list(user_input)
            what_next = input("Would you like to pick a roll, go back to main menu, or quit? (roll,menu,quit): ")
            if what_next == "roll":
                user_input = input("Which roll would you like to see a description and picture of?: ")
                pick_roll(user_input)
            elif what_next == "menu":
                recs.clear()
                cart.clear()
                continue
            elif what_next == "quit":
                print("Thank you for shopping!")
                break
            else:
                print("Sorry, the computer was unable to process your input. Please try again.")
                recs.clear()
                cart.clear()
                continue
            what_next = input("Would you like to add a roll to cart, look at another roll, go back to main menu, or quit? (cart,roll,menu,quit): ")
            if what_next == "cart":
                user_input = input("Which roll would you like to add to cart?: ")
                roll_to_cart(user_input)
            elif what_next == "roll":
                user_input = input("Which roll would you like to see a description and picture of?: ")
                pick_roll(user_input)
            elif what_next == "menu":
                recs.clear()
                cart.clear()
                continue
            elif what_next == "quit":
                print("Thank you for shopping!")
                break
            else:
                print("Sorry, the computer was unable to process your input. Please try again.")
                recs.clear()
                cart.clear()
                continue
            while True:
                what_next = input("Would you like to check out, add a roll to cart, look at a another roll, go back to main menu, or quit? (check out,cart,roll,menu,quit): ")
                if what_next == "check out":
                    purchase_cart()
                    check_out = input("Check out? (yes,no): ")
                    if check_out == "yes":
                        print("Enjoy!")
                        exit()
                    elif check_out == "no":
                        user_input = input("Would you like to go back to main menu, keep shopping with current cart, or quit? (menu,shopping,quit): ")
                        if user_input == "menu":
                            recs.clear()
                            cart.clear()
                            break
                        elif user_input == "shopping":
                            continue
                        elif user_input == "quit":
                            print("Thank you for shopping!")
                            exit()
                        else:
                            print("Sorry, the computer was unable to process your input. Please try again.")
                            continue
                elif what_next == "cart":
                    user_input = input("Which roll would you like to add to cart?: ")
                    roll_to_cart(user_input)
                elif what_next == "roll":
                    user_input = input("Which roll would you like to see a description and picture of?: ")
                    pick_roll(user_input)
                elif what_next == "menu":
                    recs.clear()
                    cart.clear()
                    break
                elif what_next == "quit":
                    print("Thank you for shopping!")
                    exit()
                else:
                    print("Sorry, the computer was unable to process your input. Please try again.")
                    continue
        if ingredient == "toppings":
            user_input = input("What topping do you want inside your roll?: ")
            make_topping_list(user_input)
            what_next = input("Would you like to pick a roll, go back to main menu, or quit? (roll,menu,quit): ")
            if what_next == "roll":
                user_input = input("Which roll would you like to see a description and picture of?: ")
                pick_roll(user_input)
            elif what_next == "menu":
                recs.clear()
                cart.clear()
                continue
            elif what_next == "quit":
                print("Thank you for shopping!")
                break
            else:
                print("Sorry, the computer was unable to process your input. Please try again.")
                recs.clear()
                cart.clear()
                continue
            what_next = input("Would you like to add a roll to cart, look at another roll, go back to main menu, or quit? (cart,roll,menu,quit): ")
            if what_next == "cart":
                user_input = input("Which roll would you like to add to cart?: ")
                roll_to_cart(user_input)
            elif what_next == "roll":
                user_input = input("Which roll would you like to see a description and picture of?: ")
                pick_roll(user_input)
            elif what_next == "menu":
                recs.clear()
                cart.clear()
                continue
            elif what_next == "quit":
                print("Thank you for shopping!")
                break
            else:
                print("Sorry, the computer was unable to process your input. Please try again.")
                recs.clear()
                cart.clear()
                continue
            while True:
                what_next = input("Would you like to check out, add a roll to cart, look at a another roll, go back to main menu, or quit? (check out,cart,roll,menu,quit): ")
                if what_next == "check out":
                    purchase_cart()
                    check_out = input("Check out? (yes,no): ")
                    if check_out == "yes":
                        print("Enjoy!")
                        exit()
                    elif check_out == "no":
                        user_input = input("Would you like to go back to main menu, keep shopping with current cart, or quit? (menu,shopping,quit): ")
                        if user_input == "menu":
                            recs.clear()
                            cart.clear()
                            break
                        elif user_input == "shopping":
                            continue
                        elif user_input == "quit":
                            print("Thank you for shopping!")
                            exit()
                        else:
                            print("Sorry, the computer was unable to process your input. Please try again.")
                            continue
                elif what_next == "cart":
                    user_input = input("Which roll would you like to add to cart?: ")
                    roll_to_cart(user_input)
                elif what_next == "roll":
                    user_input = input("Which roll would you like to see a description and picture of?: ")
                    pick_roll(user_input)
                elif what_next == "menu":
                    recs.clear()
                    cart.clear()
                    break
                elif what_next == "quit":
                    print("Thank you for shopping!")
                    exit()
                else:
                    print("Sorry, the computer was unable to process your input. Please try again.")
                    continue

#main
roll_recommender()

#sources
#Sushi Restaurant All Data Came From:
#Restaurant Name: Kura Sushi
#Adress: multiple locations throughout the US
#Webstite: https://kurasushi.com/menu/
