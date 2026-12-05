text = input ("enter text : " ).strip() 
i = 0 
print ("new text: " , end="")
while i<(len(text)) : 
    char = text[i] 
    if char not in "aeiouAEIOU" : 
        print ( char , end="") 
    i +=1
print()        