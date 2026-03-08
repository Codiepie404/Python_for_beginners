emt = {} #Empty Dictionary
marks = {
    "Rakib":76,
    "Rahul":56,
    "Rahat":33,
    0:"Abdur Rahman"
}
print(marks.items())
print(marks.keys())
print(marks.values())
marks.update({"Rakib":80, "Ammu":100})
print(marks)
print(marks.get("Rakib2")) # Prints None
#print(marks["Rakib2"]) # Returns an Error
print(len(marks))