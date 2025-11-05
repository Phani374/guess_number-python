import random

target = random.randint(1,100)

while True:
    user_num = input("Guess the target value: or Quit(Q): ")
    if(user_num=="Q"):
        break
    
    user_num = int(user_num)
    if user_num == target :
        print("Success!! You guessed the number")
        break
    elif user_num < target :
        print("The number is smaller than target.take a bigger guess... ")
    else :
        print("the number is larger than the target.take a smaller guess...")


print("-----GAME OVER-----")