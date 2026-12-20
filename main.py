guess = int(input("what is your guess for the game..?:"))
input("you will get 4 options : 1. ice cold    2. cold   3. normal 4. hot")
input("you will get only 5 attempts")
total = 1
i = 50
secret = hot
while i <= 5:
    total = i
if  guess == "ice cold ":
    print("nice try , but try again.4 chances left")
elif guess == "cold":
    print ("good one , but not correct.3 chances left")
elif guess == "normal":
    print("so close , but not correct.2 chances left")
else :
    print("very good , the answer is hot  ")


