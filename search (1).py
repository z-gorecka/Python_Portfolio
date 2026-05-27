#Zuzanna
#Linear Search

#init
import random
numbers = []

#functions
def linear_search():
    secret_number = random.randint(1,1000000000)
    x = 0
    print(f"The secret number is... {secret_number}.")
    for guess in range(1,1000000001):
        if guess == secret_number:
            print(f"The robot has guessed {secret_number}, the secret number!")
        else:
            x = x + 1
            continue
        print(f"It took the robot {x} attempts to find the answer.")

def binary_search():
    secret_number = random.randint(1,100)
    x = 0
    low = 1
    high = 100
    found = False
    print(f"The secret number is... {secret_number}.")
    while found == False:
            for i in range (1,101):
                mid = (low + high) // 2
                if secret_number == mid:
                    found = True
                    print(f"The robot has guessed {secret_number}, the secret number!")
                    print(f"It took the robot {x} attempts to find the answer.")
                    break
                elif secret_number > mid:
                    low = mid + 1
                    x = x + 1
                elif secret_number < mid:
                    high = mid - 1
                    x = x + 1

#main
binary_search()
