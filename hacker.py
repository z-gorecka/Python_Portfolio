#Zuzanna
#Hacker
#Analyze the data, and unravel the story that the data is showing us.

#init
import pandas as pd

data = pd.read_csv("hacker.csv")

log_id = data["Log_ID"].tolist()
ip_address = data["IP_Address"].tolist()
protocol = data["Protocol"].tolist()
data_kb = data["Data_KB"].tolist()
time = data["Time"].tolist()
description = data["Description"].tolist()

filter = []

#functions
def account_compromised(word):
    for i in range(len(description)):
        if word in description[i]:
            filter.append([i])
    print(filter)
    filter.clear()

def data_stolen(word):
    for i in range(len(description)):
        if word in description[i]:
            filter.append([i])
    print(filter)
    filter.clear()

def password_reset(word):
    for i in range(len(description)):
        if word in description[i]:
            filter.append([i])
    print(len(filter))
    filter.clear()

#main
account_compromised("Failed")
print(data.loc[[193,194,195,196]])
data_stolen("Data")
print(data.loc[[199]])
password_reset("Force")
