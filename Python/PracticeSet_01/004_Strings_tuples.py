letter="""Dear |<Name>|
        You've been selected
                            |<Date>|"""

print(letter.replace("|<Name>|", "Rakib").replace("|<Date>|","9 July, 2004"))

print(letter.find("been"))

name="Rakib is a good boy..."
print(name,"\nand also ")
print(name.replace("good", "bad")) 
#Strings are immutable which means you cant change them by running functions on them

fruits=["apple","pineApple", "Mango", "Grapes"] #this is a list

marks={87,69,14,25,36,85} # this is a string

my_tuples=(25,39,98,"Rakib","Hadi") #this is a tuple

print(marks)
print(fruits)
print(my_tuples)
# unlike strings, lists are mutable
fruits[1]="Guava"
#marks[1]="Guava" # throws an error as strings are immutable
#my_tuples[1]=58  # throws an error as tuples are immutable
print(fruits)