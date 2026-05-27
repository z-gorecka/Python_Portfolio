#Zuzanna
#Nickname

#functions
print('Welcome! This program assigns you to a fairy.')
print('Please only type in lowercase and answer questions with one of the two words provided.')
#Collect first input ftom user
def fairy():
#Basic
    element = input('Would you like your power to be a basic element or a special one? ')
    if element == 'basic':
        type = input('Would you like a calm power or an explosive one? ')
        if type == 'calm':
            location = input('Do you prefer the beach or the mountains? ')
            if location == 'beach':
                print('You are a water fairy!')
            elif location == 'mountains':
                print('You are an earth fairy!')
        elif type == 'explosive':
            temp = input('Do you prefer the hot or the cold? ')
            if temp == 'hot':
                print('You are a fire fairy!')
            elif temp == 'cold':
                print('You are a wind fairy!')
#Special
    elif element == 'special':
        type = input('Would you like a power that is magical or ordinary? ')
        if type == 'magical':
            preference = input('Do you prefer the sunlight or the shade? ')
            if preference == 'sunlight':
                print('You are a light fairy!')
            elif preference == 'shade':
                print('You are a shadow fairy!')
        elif type == 'ordinary':
            personality = input('Are you artistic or athletic? ')
            if personality == 'artistic':
                print('You are a music fairy!')
            elif personality == 'athletic':
                print('You are a strength fairy!')
#main
fairy()
