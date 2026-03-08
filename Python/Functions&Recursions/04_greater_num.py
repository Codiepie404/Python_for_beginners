def greatest(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>b and c>a):
        return c
a=3
b=9
c=6

print(f"Greatest: {greatest(a,b,c)}")