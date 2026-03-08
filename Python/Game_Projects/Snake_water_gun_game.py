import random

'''
1 for snake
-1 for water 
0 for gun
'''

computer = random.choice([-1,0,1])

meStr = input("Enter your Choice:[ s / g / w ] ")
meDict={"s":1, "w":-1,"g":0}
reverseDict={1:"Snake",-1:"Water", 0:"Gun"}

me=meDict[meStr]

print(f"Your Computer Chose: {reverseDict[computer]}")

if(computer == me):
    print("It's a Draw...")
else:
    if(computer==-1 and me ==1):
        print("You Win...")
    elif(computer==-1 and me ==0):
        print("You Lose..!")
    elif(computer==1 and me ==-1):
        print("You Lose..!")
    elif(computer==1 and me ==0):
        print("You Win...")
    elif(computer==0 and me ==-1):
        print("You Lose..!")
    elif(computer==1 and me ==-1):
        print("You Win...")

    else:
        print("Something went wrong,,!")