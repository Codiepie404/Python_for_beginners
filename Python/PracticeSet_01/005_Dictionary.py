marks={
    "Rakib": 46,
    "Hadi": 10,
    "Manik": 100,
    "Feroz": 99,
    95:"Shumon "
}
# print(marks, type(marks))
print(marks["Rakib"])
print(marks.items())
print(marks.keys())

print(marks.get("Rakibul")) # prints "none"
# print(marks["Rakibul"]) # Throws an Error

#set

s=set()
s.add(20)
s.add(20.0)
s.add("20")

print(len(s)) #Prints 2 because python doesn't differentiate between data types if the values are same

if 1<2:
    print("True")