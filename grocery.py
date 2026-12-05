grocery = {} 
while True : 
    try : 
        item = input ("item : ").lower().strip() 
        if item in grocery : 
            grocery[item] = grocery[item] + 1 
        else : 
            grocery[item] = 1 
    except EOFError : 
        break 

for item in sorted(grocery) :
    print(grocery[item] , item.upper())            