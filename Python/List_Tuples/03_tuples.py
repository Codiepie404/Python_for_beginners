a=(1, "Rakib", 48.857, False) #tuples are immutable
print(type(a))
b=() #empty tuple
print(type(b))
c=(1) #not a tuple
print(type(c))
d=(1,) #tuple with only one element
print(type(d))
cnt=a.count(48.857)
print(cnt)