import random

def checker(user):
    if user.lower() not in ['s','w', 'g']:
        print("INVALID CHOICE! Please watch the rules carefully...\n")
        exit() #Here exit funcion work as return keyword in c/java to exit from main function...

def mapper(computer):
    if computer==1:
        print("Computer chooses SNAKE")
        return "s"
    elif computer==2:
        print("Computer chooses WATER")
        return "w" 
    else:  
        print("Computer chooses GUN")
        return "g"      

print("""      
     Snake🐍 - Water💦 - Gun🔫""")

print("""
      ---------RULES---------
      1. Enter 's' for snake.
      2. Enter 'w' for water.
      3. Enter 'g' for gun.
      -----------------------
      """)

user = input("It's your turn, what you'll choose : ")
checker(user)

computer = random.randint(1,3)
computer = mapper(computer)

if (user.lower()=="s" and computer=="s") or (user.lower()=="w" and computer=="w") or (user.lower()=="g" and computer=="g"):
    print("MATCH TIE!! YOU ARE ABOUT TO WIN...")
elif (user.lower()=="s" and computer=="w") or (user.lower()=="w" and computer=="g") or (user.lower()=="g" and computer=="s"):
    print("CONGRATULATION!! YOU WON...")
else:
    print("YOU LOOSE!! BETTER LUCK NEXT TIME...\n")    