def rem(l, word):
        n=[]
        for item in l:
                if not(item == word):
                        n.append(item.strip(word))
        return n
        

l=["rakib", "Rahul", "Rakibul", "Hasan", "Rahat"]

print(rem(l, "ul "))