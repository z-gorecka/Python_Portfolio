#Zuzanna
#Rock Paper Scissors
#A simulation of the popular rock paper scissors game where the players play against the computer

#init
import random
import time

#functions
wins = 0
losses = 0
ties = 0
def rps():
    while True:
        global wins
        global losses
        global ties
        print('Rock!') #1
        print('Paper') #2
        print('Scissors!') #3
        print('Shoot!\n')
        player = input('Will you choose rock, paper, or scissors: ') #takes the player's move
        comp = random.randint(1,3)
        if player.lower() == 'rock': #has all outcomes of choosing rock
            if comp == 1:
                print('...')
                time.sleep(1) #adds suspense by adding a pause before the outcome of the player's move
                print("It's a tie!\n")
                wins = wins + 0
                losses = losses + 0
                ties = ties + 1
                print(f'Wins: {wins} ' f'Losses: {losses} ' f'Ties {ties}\n') #prints the player's scores
                keep_playing = input('Would you like to keep playing? (yes,no): ') #gives player option to exit game
                if keep_playing.lower() == 'no':
                    print('Thanks for playing!')
                    break
            elif comp == 2:
                print('...')
                time.sleep(1)
                print('Paper beats rock! You Lose!\n')
                wins = wins + 0
                losses = losses + 1
                ties = ties + 0
                print(f'Wins: {wins} ' f'Losses: {losses} ' f'Ties {ties}\n')
                keep_playing = input('Would you like to keep playing? (yes,no): ')
                if keep_playing.lower() == 'no':
                    print('Thanks for playing!')
                    break
            elif comp == 3:
                print('...')
                time.sleep(1)
                print('Rock beats scissors! You Win!\n')
                wins = wins + 1
                losses = losses + 0
                ties = ties + 0
                print(f'Wins: {wins} ' f'Losses: {losses} ' f'Ties {ties}\n')
                keep_playing = input('Would you like to keep playing? (yes,no): ')
                if keep_playing.lower() == 'no':
                    print('Thanks for playing!')
                    break
        elif player.lower() == 'paper': #has all outcomes of choosing paper
            if comp == 1:
                print('...')
                time.sleep(1)
                print("Paper beats rock! You Win!\n")
                wins = wins + 1
                losses = losses + 0
                ties = ties + 0
                print(f'Wins: {wins} ' f'Losses: {losses} ' f'Ties {ties}\n')
                keep_playing = input('Would you like to keep playing? (yes,no): ')
                if keep_playing.lower() == 'no':
                    print('Thanks for playing!')
                    break
            elif comp == 2:
                print('...')
                time.sleep(1)
                print("It's a tie!\n")
                wins = wins + 0
                losses = losses + 0
                ties = ties + 1
                print(f'Wins: {wins} ' f'Losses: {losses} ' f'Ties {ties}\n')
                keep_playing = input('Would you like to keep playing? (yes,no): ')
                if keep_playing.lower() == 'no':
                    print('Thanks for playing!')
                    break
            elif comp == 3:
                print('...')
                time.sleep(1)
                print('Scissors beat paper! You Lose!\n')
                wins = wins + 0
                losses = losses + 1
                ties = ties + 0
                print(f'Wins: {wins} ' f'Losses: {losses} ' f'Ties {ties}\n')
                keep_playing = input('Would you like to keep playing? (yes,no): ')
                if keep_playing.lower() == 'no':
                    print('Thanks for playing!')
                    break
        elif player.lower() == 'scissors': #has all outcomes of choosing scissors
            if comp == 1:
                print('...')
                time.sleep(1)
                print("Rock beats scissors! You Lose!\n")
                wins = wins + 0
                losses = losses + 1
                ties = ties + 0
                print(f'Wins: {wins} ' f'Losses: {losses} ' f'Ties {ties}\n')
                keep_playing = input('Would you like to keep playing? (yes,no): ')
                if keep_playing.lower() == 'no':
                    print('Thanks for playing!')
                    break
            elif comp == 2:
                print('...')
                time.sleep(1)
                print('Scissors beat paper! You Win!\n')
                wins = wins + 1
                losses = losses + 0
                ties = ties + 0
                print(f'Wins: {wins} ' f'Losses: {losses} ' f'Ties {ties}\n')
                keep_playing = input('Would you like to keep playing? (yes,no): ')
                if keep_playing.lower() == 'no':
                    print('Thanks for playing!')
                    break
            elif comp == 3:
                print('...')
                time.sleep(1)
                print("It's a tie!\n")
                wins = wins + 0
                losses = losses + 0
                ties = ties + 1
                print(f'Wins: {wins} ' f'Losses: {losses} ' f'Ties {ties}\n')
                keep_playing = input('Would you like to keep playing? (yes,no): ')
                if keep_playing.lower() == 'no':
                    print('Thanks for playing!')
                    break
        else: #makes sure that if a player does not provide the correct input, they are politely redirected
            print('The computer is unable to process your input. Please input rock, paper, or scissors.\n')
            continue
#main
rps()
