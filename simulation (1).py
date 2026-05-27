#Zuzanna
#The Race Simulation

#init
import random
finish_line = 50 #Finish Line
tortoise_pos = 0 #Starting Postition
hare_pos = 0 #Starting Position
is_hare_asleep = False #Hare Starts Awake
tortoise_wins = 0 #Number of times tortoise wins the race
hare_wins = 0 #Number of times hare wins the race

#functions
def race():
    global finish_line,tortoise_pos,hare_pos,is_hare_asleep,tortoise_wins,hare_wins
    while tortoise_pos < finish_line and hare_pos < finish_line:
        tortoise_pos = random.randint(1,3) + tortoise_pos # Tortoise always moves a short distance between 1 - 3 meters at random
        sleep_num = random.randint(1,100)
        if sleep_num <= 80: # Hare has a 80% chance of falling a sleep for a turn
            x = 0
        else:
            hare_pos = random.randint(1,10) + hare_pos # If Hare is awake, it will move 1 - 10 meters at random
    if tortoise_pos >= finish_line: #Determine the winners
        tortoise_wins = tortoise_wins + 1
    else:
        hare_wins = hare_wins + 1
def simulation():
    global finish_line,tortoise_pos,hare_pos,is_hare_asleep,tortoise_wins,hare_wins
    for i in range(100000):
        race()
        tortoise_pos = 0
        hare_pos = 0
    print(f"🐢 Tortoise wins: {tortoise_wins} |🐇 Hare wins: {hare_wins}")
#main
simulation()
