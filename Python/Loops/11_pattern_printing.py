n=int(input("Enter the number: "))

for i in range (1,n+1):
    print(" "*(n-i),end="") # ,end="" prevents to generate a new line 
    print("*"*(2*i-1),end="") # condition for odd number series
    print("")