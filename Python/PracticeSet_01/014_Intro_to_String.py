name = "My name is Rakib"
name1=name[0:5] #slicing start from index 0 all the way to index 5 (excluding 5)
print(name1)
name2=name[0:10:2] #slicing (with skip values) start from index 0 all the way to index 10 (excluding 10) with a step of 2
print(name2)
name3=name[0:10:-1] #slicing (with skip values) start from index 0 all the way to index 10 (excluding 10) with a step of -1
print(name3)
print(len(name))
print(name.endswith("ib"))
print(name.startswith("my"))
print(name.capitalize()) #capitalizes only the first word
print(name.find("i"))
replaced_str = (name.replace("Rakib", "Rahul"))
print(replaced_str)