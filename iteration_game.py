#Zuzanna and Niki
#Iteration Game
#Create the basic version of the game. The computer chooses a random number, and players guess until they get it right.

#init
import random
import time
#functions
print('Welcome to the guessing game!')
def iteration():
    limit = 0
    difficulty = input('Would you like to play easy, medium, or hard?: ').lower()
    if difficulty == 'easy':
        number = random.randint(0,20)
        start_time = time.perf_counter()
        end_time = time.perf_counter()
        elapsed_time = end_time - start_time
        while True:
            guess = int(input('Please guess a number in between 0-20: '))
            if guess == number:
                print('Congrats! You won the game!')
                end_time = time.perf_counter()
                elapsed_time = end_time - start_time
                print(f'Elapsed_time: {elapsed_time:.4f} seconds')
                if elapsed_time < 10:
                     print('You get 20 points')
                elif elapsed_time > 10:
                     print('You get 10 points')
                break
            elif limit > 5:
                print('You Lost!')
                end_time = time.perf_counter()
                elapsed_time = end_time - start_time
                print(f'Elapsed_time: {elapsed_time:.4f} seconds')
                break
            else:
                print('Keep guessing: ')
                if guess > number:
                    print('Too High!')
                elif guess < number:
                    print('Too Low!')
                limit = limit + 1
    elif difficulty == 'medium':
                number = random.randint(0,25)
                start_time = time.perf_counter()
                end_time = time.perf_counter()
                elapsed_time = end_time - start_time
                while True:
                    guess = int(input('Please guess a number in between 0-25: '))
                    if guess == number:
                        print('Congrats! You won the game!')
                        end_time = time.perf_counter()
                        elapsed_time = end_time - start_time
                        print(f'Elapsed_time: {elapsed_time:.4f} seconds')
                        if elapsed_time < 10:
                            print('You get 30 points')
                        elif elapsed_time > 10:
                            print('You get 20 points')
                            break
                    elif limit > 3:
                        print('You Lost!')
                        end_time = time.perf_counter()
                        elapsed_time = end_time - start_time
                        print(f'Elapsed_time: {elapsed_time:.4f} seconds')
                        break
                    else:
                        print('Keep guessing: ')
                        if guess > number:
                            print('Too High!')
                        elif guess < number:
                            print('Too Low!')
                        limit = limit + 1
    elif difficulty == 'hard':
                 number = random.randint(0,30)
                 start_time = time.perf_counter()
                 end_time = time.perf_counter()
                 elapsed_time = end_time - start_time
                 while True:
                    guess = int(input('Please guess a number in between 0-30: '))
                    if guess == number:
                        print('Congrats! You won the game!')
                        end_time = time.perf_counter()
                        elapsed_time = end_time - start_time
                        print(f'Elapsed_time: {elapsed_time:.4f} seconds')
                        if elapsed_time < 10:
                            print('You get 50 points')
                        elif elapsed_time > 10:
                            print('You get 40 points')
                        break
                    elif limit > 3:
                        print('You Lost!')
                        end_time = time.perf_counter()
                        elapsed_time = end_time - start_time
                        print(f'Elapsed_time: {elapsed_time:.4f} seconds')
                        break
                    else:
                        print('Keep guessing: ')
                        if guess > number:
                            print('Too High!')
                        elif guess < number:
                            print('Too Low!')
                        limit = limit + 1

#main
iteration()

