import inflect
names =[] 
while True: 
    try :
        name = input("enter the names : ") 
        names.append(name)
    except EOFError : break 

p = inflect.engine()
print ("adieu ,adieu to " , p.join(names))