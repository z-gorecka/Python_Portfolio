#Zuzanna
#To Do List

#init
global grocery_list
global done_list
grocery_list = [] #The user's grocery list
done_list = [] #The user's purchased items list
#function
def todo():
    global grocery_list
    global done_list
    print("Hello! Welcome to your grocery list!")
    while True:
        selection = input("\nWhat would you like to do? (add, mark bought, remove/clear, exit): ") #Gives user options
        if selection == 'add': #Allows user to add items to grocery list
            new_item = input("What would you like to add to your list?: ")
            grocery_list.append(new_item)
            print(f"\nGrocery list: {str(grocery_list)}") #Shows user updated grocery list
            print(f"Purchased items: {str(done_list)}") #Shows user updated purchased list

        elif selection== 'mark bought': #Allows user to move a purchased item from their grocery list to their purchased list
            moved_item = input("What item do you want to move to the 'purchased items' list?: ")
            if moved_item in grocery_list:
                grocery_list.remove(moved_item)
                done_list.append(moved_item)
                print(f"\nGrocery list: {str(grocery_list)}")
                print(f"Purchased items: {str(done_list)}")
            else: #Happens when user tries to move an item that is not in their grocery list
                print('This item is not in your list. Please remove an item in your list.')

        elif selection == 'remove/clear':#Allows user to remove an item from their grocery list or clear their whole grocery list
            which_one = input("Would you like to remove one item or clear the whole list? (remove, clear): ")
            if which_one == 'remove':
                 removed_item = input("What item do you want to remove?: ")
                 if removed_item in grocery_list:
                      grocery_list.remove(removed_item)
                      print(f"\nGrocery list: {str(grocery_list)}")
                      print(f"Purchased items: {str(done_list)}")
                 else: #Happens when user tries to remove an item that is not in their grocery list
                      print('This item is not in your list. Please remove an item in your list.')
            elif which_one == 'clear':
                 grocery_list.clear()
                 print(f"\nGrocery list: {str(grocery_list)}")
                 print(f"Purchased items: {str(done_list)}")
            else: #Happens when user inputs anything other than 'remove' or 'clear'
                 exit = input("The computer was unable to process your input. What would you like to do? (try again, exit): ")
                 if exit.lower() == 'exit':
                      break

        elif selection == 'exit': #Allows user to exit app
                print("Bye!")
                break

        else: #Happens when user inputs anything other then requested (add, mark bought, remove/clear, or exit)
            exit = input("The computer was unable to process your input. What would you like to do? (try again, exit): ")
            if exit.lower() == 'exit':
                break

#main
todo() #Runs program
