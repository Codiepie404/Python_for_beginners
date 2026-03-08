#Function Definition
def avg():
    total=0
    for item in range (3):
        num=int(input("Enter a number: "))
        total+=num
    
    average=total/3

#    print("average: ",average)
    print(f"Average: {average}")

avg() #Function Call