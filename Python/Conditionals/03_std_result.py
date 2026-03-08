a1=int(input("Enter a number: "))
if(a1<0 or a1>100):
    print("Invalid Input..!")
a2=int(input("Enter a number: "))
if(a2<0 or a2>100):
    print("Invalid Input..!")
a3=int(input("Enter a number: "))
if(a3<0 or a3>100):
    print("Invalid Input..!")
a4=int(input("Enter a number: "))
if(a4<0 or a4>100):
    print("Invalid Input..!")

total_percent = (100*(a1+a2+a3+a4))/400

if(total_percent<=40 or a1<33 or a2<33 or a3<33 or a4<33):
    print("You Failed..!", total_percent)
else:
    print("Congratulations, You've passed..!", total_percent)