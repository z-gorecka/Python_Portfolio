#Zuzanna
#Mock AP Exam Project
#The purpose of my program is to help users choose a dog breed that meets their needs.

#init
import pandas as pd
import webbrowser

data = pd.read_csv("dogs_data.csv")

name = data["Name"].tolist()
breed_group = data["Breed Group"].tolist()
bred_for = data["BredFor"].tolist()
min_weight = data["Minimum Weight"].tolist()
max_weight = data["Maximum Weight"].tolist()
temperament = data["Temperament"].tolist()
image = data["Image"].tolist()

filter = []

#functions
def get_dog_size(size):
    if size == "tiny":
        for i in range(len(min_weight)):
            if min_weight[i] <= 10:
                filter.append(name[i])
        print(f"You should get a {filter}")
        filter.clear()
    elif size == "small":
        for i in range(len(min_weight)):
            if min_weight[i] >= 11 and min_weight[i] <= 25:
                filter.append(name[i])
        print(f"You should get a {filter}")
        filter.clear()
    elif size == "medium":
        for i in range(len(min_weight)):
            if min_weight[i] >= 26 and min_weight[i] <= 60:
                filter.append(name[i])
        print(f"You should get a {filter}")
        filter.clear()
    elif size == "large":
        for i in range(len(min_weight)):
            if min_weight[i] >= 60:
                filter.append(name[i])
        print(f"You should get a {filter}")
        filter.clear()
def get_breed_info(breed_name):
    x = 0
    for i in range(len(name)):
        if breed_name in name[i]:
            print(f"{name[i]} has a teperament of {temperament[i]}.")
            webbrowser.open(image[i])
            x = 1
    if x == 0:
        print("Sorry, this breed isn't in the database. Please input another breed.")

def find_breed(purpose):
    x = 0
    for i in range(len(name)):
        if purpose in bred_for[i]:
            print(f"You should get the {name[i]}.")
            x = 1
    if x == 0:
        print("Sorry, this purpose isn't in the database. Please input another breed.")

def dog_project():
    while True:
        print("Welcome to the dog info finder!")
        user_input = input("What would would you like to know?: "
            "(dog breed based on size, temperament and image based on breed, dog breed based on purpose): ").lower()
        if user_input == "dog breed based on size":
            user_input = input("What size dog are you looking for? (tiny,small,medium,large): ")
            get_dog_size(user_input)
            what_next = input("Would you like to quit? (yes,no): ")
            if what_next == "yes":
                break
        elif user_input == "temperament and image based on breed":
            user_input = input("Which breed are you interested in learning more about?: ")
            get_breed_info(user_input)
            what_next = input("Would you like to quit? (yes,no): ")
            if what_next == "yes":
                break
        elif user_input == "dog breed based on purpose":
            user_input = input("What kind of purpose do you want your dog to fulfill?: ")
            find_breed(user_input)
            what_next = input("Would you like to quit? (yes,no): ")
            if what_next == "yes":
                break
        else:
            what_next = input("Sorry, this command does not work. Would you like to quit? (yes,no): ")
            if what_next == "yes":
                break

#main
dog_project()
#sources
#Dog Dataset
#Website Name: Code.org
#URL: https://code.org/en-US
#Dataset Source:https://thedogapi.com/en
