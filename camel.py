camelName = input ("camelName: ")
i=0
while i< len(camelName):
    char = camelName[i] 
    if char.isupper() : 
        print("_" + char.lower() , end=(""))
    else :
        print(char , end=("")) 
    i+=1
print()
