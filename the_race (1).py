#Zuzanna
#The Race

#init
import random
finish_line = 50 #Finish Line
tortoise_pos = 0 #Starting Postition
hare_pos = 0 #Starting Position
is_hare_asleep = False #Hare Starts Awake

#functions
def race():
    global finish_line,tortoise_pos,hare_pos,is_hare_asleep
    while tortoise_pos < finish_line and hare_pos < finish_line:
        tortoise_pos = random.randint(1,3) + tortoise_pos
        sleep_num = random.randint(1,100)
        if sleep_num <= 30:
            print("The hare is sleeping.")
        else:
            hare_pos = random.randint(1,10) + hare_pos
        print(f"Tortoise: {tortoise_pos} | Hare: {hare_pos}")
    if tortoise_pos >= finish_line:
        print("🐢 The Tortoise wins!")
    else:
        print("🐇 The Hare wins!")
#main
race()
