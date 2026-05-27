#Zuzanna
#Images
#Tutorial on how to open images using python.

#init
import webbrowser
urls = ["https://tinyurl.com/yfcewdat","https://tinyurl.com/33xvwxmz","https://tinyurl.com/z4fc8svd","https://tinyurl.com/3akp7fnx","https://tinyurl.com/mrbxzhc3","https://tinyurl.com/4bxk2hp3","https://tinyurl.com/yrdym2sc",]
#functions
def image_recommender():
    terrain = input('Do you prefer the land, water, or air?: ')
    if terrain == 'land':
        wheels = input('How many wheels do you want? (two,four): ')
        if wheels == 'four':
            print('You should get a car!')
            webbrowser.open(urls[0])
        elif wheels == 'two':
            speed = input("Do you want something fast or slow?: ")
            if speed == 'fast':
                print('You should get a motorcycle!')
                webbrowser.open(urls[1])
            elif speed == "slow":
                print('You should get a bicycle!')
                webbrowser.open(urls[2])
    elif terrain == 'water':
        size = input('Do you want something big or small?: ')
        if size == 'big':
            print('You should get a yaht!')
            webbrowser.open(urls[3])
        elif size == 'small':
            print('You should get a sailboat!')
            webbrowser.open(urls[4])
    elif terrain == 'air':
        passengers = input('How many passengers do you want to fit? (4,10): ')
        if passengers == '4':
            print('You should get a helicopter!')
            webbrowser.open(urls[5])
        elif passengers == '10':
            print('You should get a private jet!')
            webbrowser.open(urls[6])
#main
image_recommender()

#sources
#picture of car
#website name: topgear.com
#url: https://www.topgear.com/car-news/electric/here-are-25-longest-range-electric-cars-you-can-buy-uk-today
#author name: Peter Rawlins
#date: February 19, 2026
#article title: Here are 25 of the longest-range electric cars you can buy in the UK today

#picture of motocycle
#website name: cycleworld.com
#url: https://www.cycleworld.com/motorcycle-news/tvs-efx-30-electric-motorcycle/
#author name: Ben Purvis
#date: February 23, 2026
#article title: TVS eFX 30 Points to Electric Future

#picture of bicycle
#website name: bicycling.com
#url: https://www.bicycling.com/bikes-gear/a70223320/cannondale-supersix-evo-gen-5-review/
#author name: Tara Seplavy
#date: February 17, 2026
#article title: I Crashed Cannondale’s New SuperSix Evo on Ride One. It’s Still Among 2026’s Best Road Bikes.

#picture of yaht
#website name: boatinternational.com
#url: https://www.boatinternational.com/yachts/editorial-features/best-superyachts-for-honeymoon-charter
#author name: Gemma Harris
#date: February 13, 2026
#article title: Honeymoon Retreats: The Most Romantic Charter Yachts

#picture of sailboat
#website name: sailmagazine.com
#url: https://sailmagazine.com/cruising/cruising-tips/cruising-tips/
#author name: Tom Cunliffe
#date: February 19, 2026
#article title: Cruising Tips

#picture of helicopter
#website name: verticalmag.com
#url: https://verticalmag.com/news/airbus-helicopters-sees-further-growth-as-market-rebound-continues-in-2024/
#author name: Oliver Johnson
#date: January 29, 2025
#article title: Airbus Helicopters sees further growth as market rebound continues in 2024

#picture of private jet
#website name: bjtonline.com
#url: https://bjtonline.com/business-jet-news/a-look-inside-cessnas-citation-ascend
#author name: Ian Whelan
#date: January 2025
#article title: A Look Inside Cessna's Citation Ascend
