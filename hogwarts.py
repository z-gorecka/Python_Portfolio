#Zuzanna
#Hogwarts
#Create a program that prompts the user for their name and simulates being assigned one of the 4 hogwarts houses

#init
import time
import random
#functions
def main():
    while True:
        print('Welcome to Howarts!')
        name = input('What is your name: ').lower()
        print('...')
        time.sleep(1)
        print('...')
        time.sleep(1)
        print('...')
        time.sleep(1)
        print(house(name))
        reassign = input('Would you like to be reasigned (yes,no)?: ').lower()
        if reassign == 'no':
            print('Bye!')
            break
        elif reassign == 'yes':
            print(f'You entered: {reassign} You will be put in a different house now.')
def house(name):
    if name == 'hermione' or name == 'harry' or name == 'ron':
        return('Gryffindor')
    elif name == 'newt' or name == 'nymphandora' or name == 'pomona':
        return('Hufflepuff')
    elif name == 'luna' or name == 'cho' or name == 'filius':
        return('Ravenclaw')
    elif name == 'voldemort' or name == 'draco' or name == 'severus':
        return('Slytherin')
    else:
        num = random.randint(1,4)
        if num == 1:
            return('Gryffindor')
        elif num == 2:
            return('Hufflepuff')
        elif num == 3:
            return('Ravenclaw')
        elif num == 4:
            return('Slytherin')
#main
main()
