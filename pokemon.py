#Zuzanna and Niki
#Pokemon Development
#init
import random
import time
#functions
#    if level >= 5: name = 'Charmeleon' elif level >= 15
level = 0
name = 'Charmander'
day = 0
mood = 'Neutral'
def main():
    print('Welcome to Pokemon! What would you like to do?')
    while True:
        outcome = input('What would you like to do today (train,gym battle,boss battle,info,exit): ').lower()
        if outcome == 'train':
            trains()
        elif outcome == 'gym battle':
            gym_battle()
        elif outcome == 'boss battle':
            boss_battle()
        elif outcome == 'info':
            info()
        elif outcome == 'exit':
            print('Thanks for playing!')
            break
def trains():
        global level
        global day
        global mood
        day = day + 1
        print(f'It is day {day}')
        work_out = input('How would you like to train your pokemon (push-ups,running): ')
        if work_out == 'push-ups':
            mood = 'accomplished'
            print('...')
            time.sleep(1)
            print(f'Your {name} did 10 push-ups')
            level = level + 1
            print(f'Your {name} is now level {level}')
            print(f'You =r {name} feels {mood}')
            evolve()
        elif work_out == 'running':
             mood = 'accomplished'
             print('...')
             time.sleep(1)
             print(f'Your {name} ran 1 mile')
             level = level + 1
             print(f'Your {name} is now level {level}')
             print(f'Your {name} feels {mood}')
             evolve()
def info():
    global name
    global level
    print(f'Your pokemon is called {name}')
    print(f'Your {name} is level {level}')
    if name == 'Charmander':
        charmander()
    elif name == 'Charmeleon':
        charmeleon()
    elif name == 'Charizard':
        charizard()
def evolve():
    global name
    if level >= 3:
        name = 'Charmeleon'
    if level >= 4:
        name = 'Charizard'
def gym_battle():
    global name
    global level
    global day
    global mood
    day = day + 1
    print(f'It is day {day}')
    print('You are battling a trainer.')
    print('...')
    print('...')
    print('...')
    time.sleep(1)
    number = random.randint(1,10)
    if number >= 7:
        mood = 'upset'
        print('You lose!')
        print(f'Your {name} has leveled up 0 levels and feels {mood}')
    elif number <= 6:
        level = level + 2
        mood = 'happy'
        print('You won!')
        print(f'Your {name} leveled up 2 levels and feels {mood}!')
def boss_battle():
    global name
    global level
    global day
    global mood
    day = day + 1
    print(f'It is day {day}')
    print('You are battling Mewtwo.')
    print('...')
    print('...')
    print('...')
    time.sleep(1)
    if level < 10:
        number = random.randint(1,20)
        if number <= 5:
            level = level + 10
            mood = 'happy'
            print('VICTORY!')
            print(f'Your {name} has leveled up 10 levels and feels {mood}')
        elif number >= 6:
            mood = 'upset'
            print('You Lost!')
            print(f'Your {name} leveled up 0 levels and feels {mood}')
    elif level >= 10:
        number = random.randint(1,20)
        if number <= 10:
            mood = 'upset'
            print('You lose!')
            print(f'Your {name} has leveled up 0 levels and feels {mood}')
        elif number >= 11:
            level = level + 10
            mood = 'happy'
            print('VICTORY!')
            print(f'Your {name} leveled up 10 levels and feels {mood}')
    elif level >= 20:
        number = random.randint(1,20)
        if number <= 5:
            mood = 'upset'
            print('You Lose!')
            print(f'Your {name} has leveled up 0 levels and feels {mood}')
        elif number >= 15:
            level = level + 10
            mood = 'happy'
            print('VICTORY!')
            print(f'Your {name} leveled up 10 levels and feels {mood}')

def charmander():
    print((r"             _.--\"\"`-..\n"))
    print((r"           ,'          `.\n"))
    print((r"         ,'          __  `.\n"))
    print((r"        /|          \" __   \\\n"))
    print((r"       , |           / |.   .\n"))
    print((r"       |,'          !_.'|   |\n"))
    print((r"     ,'             '   |   |\n"))
    print((r"    /              |`--'|   |\n"))
    print((r"   |                `---'   |\n"))
    print((r"    .   ,                   |                       ,\".\n"))
    print((r"     ._     '           _'  |                    , ' \\ `\n"))
    print((r" `.. `.`-...___,...---\"\"    |       __,.        ,`\"   L,|\n"))
    print((r" |, `- .`._        _,-,.'   .  __.-'-. /        .   ,    \\\n"))
    print(("-:..     `. `-..--_.,.<       `\"      / `.        `-/ |   .\n"))
    print((r" `,         \"\"\"\"'     `.              ,'         |   |  ',,\n"))
    print((r"   `.      '            '            /          '    |'. |/\n"))
    print((r"     `.   |              \\       _,-'           |       ''\n"))
    print((r"       `._'               \\   '\"\\                .      |\n"))
    print((r"          |                '     \\                `._  ,'\n"))
    print((r"          |                 '     \\                 .'|\n"))
    print((r"          |                 .      \\                | |\n"))
    print((r"          |                 |       L              ,' |\n"))
    print((r"          `                 |       |             /   '\n"))
    print((r"           \\                |       |           ,'   /\n"))
    print((r"         ,' \\               |  _.._ ,-..___,..-'    ,'\n"))
    print((r"        /     .             .      `!             ,j'\n"))
    print((r"       /       `.          /        .           .'/\n"))
    print((r"      .          `.       /         |        _.'.'\n"))
    print((r"       `.          7`'---'          |------\"'_.'\n"))
    print((r"      _,.`,_     _'                ,''-----\"'\n"))
    print((r"  _,-_    '       `.     .'      ,\\\n"))
    print((r"  -\" /`.         _,'     | _  _  _.|\n"))
    print((r"   \"\"--'---\"\"\"\"\"'        `' '! |! /\n"))
    print((r"                           `\" \" -' mh\n"))
    print(("\n"))
    print(("\n"))
def charmeleon():
    print((r"                     ,-'`\\\n"))
    print((r"                 _,\"'    j\n"))
    print((r"          __....+       /               .\n"))
    print((r"      ,-'\"             /               ; `-._.'.\n"))
    print((r"     /                (              ,'       .'\n"))
    print((r"    |            _.    \\             \\   ---._ `-.\n"))
    print((r"    ,|    ,   _.'  Y    \\             `- ,'   \\   `.`.\n"))
    print((r"    l'    \\ ,'._,\\ `.    .              /       ,--. l\n"))
    print((r" .,-        `._  |  |    |              \\       _   l .\n"))
    print((r"/              `\"--'    /              .'       ``. |  )\n"))
    print((".\\    ,                 |                .        \\ `. '\n"))
    print(("`.                .     |                '._  __   ;. \\'\n"))
    print((r" `-..--------...'       \\                  `'  `-\"'.  \\\n"))
    print((r"     `......___          `._                        |  \\\n"))
    print((r"              /`            `..                     |   .\n"))
    print((r"             /|                `-.                  |    L\n"))
    print((r"            / |               \\   `._               .    |\n"))
    print((r"          ,'  |,-\"-.   .       .     `.            /     |\n"))
    print((r"        ,'    |     '   \\      |       `.         /      |\n"))
    print((r"      ,'     /|       \\  .     |         .       /       |\n"))
    print((r"    ,'      / |        \\  .    +          \\    ,'       .'\n"))
    print((r"   .       .  |         \\ |     \\          \\_,'        / j\n"))
    print((r"   |       |  L          `|      .          `        ,' '\n"))
    print((r"   |    _. |   \\          /      |           .     .' ,'\n"))
    print((r"   |   /  `|    \\        .       |  /        |   ,' .'\n"))
    print((r"   |   ,-..\\     -.     ,        | /         |,.' ,'\n"))
    print((r"   `. |___,`    /  `.   /`.       '          |  .'\n"))
    print((r"     '-`-'     j     ` /.\"7-..../|          ,`-'\n"))
    print((r"               |        .'  / _/_|          .\n"))
    print((r"               `,       `\"'/\"'    \\          `.\n"))
    print((r"                 `,       '.       `.         |\n"))
    print((r"            __,.-'         `.        \\'       |\n"))
    print((r"           /_,-'\\          ,'        |        _.\n"))
    print((r"            |___.---.   ,-'        .-':,-\"`\\,' .\n"))
    print((r"                 L,.--\"'           '-' |  ,' `-.\\\n"))
    print((r"                                       `.' mh\n"))
def charizard():
    print((r"                .\"-,.__\n"))
    print((r"                `.     `.  ,\n"))
    print((r"             .--'  .._,'\"-' `.\n"))
    print((r"            .    .'         `'\n"))
    print((r"            `.   /          ,'\n"))
    print((r"              `  '--.   ,-\"'\n"))
    print((r"               `\"`   |  \\\n"))
    print((r"                  -. \\, |\n"))
    print((r"                   `--Y.'      ___.\n"))
    print((r"                        \\     L._, \\\n"))
    print((r"              _.,        `.   <  <\\                _\n"))
    print((r"            ,' '           `, `.   | \\            ( `\n"))
    print((r"         ../, `.            `  |    .\\`.           \\ \\_\n"))
    print((r"        ,' ,..  .           _.,'    ||\\l            )  '\".\n"))
    print((r"       , ,'   \\           ,'.-.`-._,'  |           .  _._`.\n"))
    print((r"     ,' /      \\ \\        `' ' `--/   | \\          / /   ..\\\n"))
    print((r"   .'  /        \\ .         |\\__ - _ ,'` `        / /     `.`.\n"))
    print((r"   |  '          ..         `-...-\"  |  `-'      / /        . `.\n"))
    print((r"   | /           |L__           |    |          / /          `. `.\n"))
    print((r"  , /            .   .          |    |         / /             ` `\n"))
    print((r" / /          ,. ,`._ `-_       |    |  _   ,-' /               ` \\\n"))
    print((r"/ .           \\\"`_/. `-_ \\_,.  ,'    +-' `-'  _,        ..,-.    \\`.\n"))
    print((".  '         .-f    ,'   `    '.       \\__.---'     _   .'   '     \\ \\\n"))
    print(("' /          `.'    l     .' /          \\..      ,_|/   `.  ,'`     L`\n"))
    print(("|'      _.-\"\"` `.    \\ _,'  `            \\ `.___`.'\"`-.  , |   |    | \\\n"))
    print(("||    ,'      `. `.   '       _,...._        `  |    `/ '  |   '     .|\n"))
    print(("||  ,'          `. ;.,.---' ,'       `.   `.. `-'  .-' /_ .'    ;_   ||\n"))
    print(("|| '              V      / /           `   | `   ,'   ,' '.    !  `. ||\n"))
    print(("||/            _,-------7 '              . |  `-'    l         /    `||\n"))
    print((". |          ,' .-   ,' ||               | .-.        `.      .'     ||\n"))
    print((r"`'        ,'    `\".'    |               |    `.        '. -.'       `'\n"))
    print((r"         /      ,'      |               |,'    \\-.._,.'/'\n"))
    print((r"         .     /        .               .       \\    .''\n"))
    print((r"       .`.    |         `.             /         :_,'.'\n"))
    print((r"         \\ `...\\   _     ,'-.        .'         /_.-'\n"))
    print((r"          `-.__ `,  `'   .  _.>----''.  _  __  /\n"))
    print((r"               .'        /\"'          |  \"'   '_\n"))
    print((r"              /_|.-'\\ ,\".             '.'`__'-( \\\n"))
    print((r"                / ,\"'\"\\,'               `/  `-.|\" mh\n"))

#main
main()
