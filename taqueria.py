items = {
    "apple": 15.0 , "banana": 10.5 ,"milk": 25.0 , 
    "bread": 12.0 ,"eggs": 45.0 , "cheese": 35.5 ,  
    "rice": 30.0, "sugar": 28.0 ,"tea": 20.0, "coffee": 65.0
} 

total=0
while True: 
    try : 
        item =input("item: ").lower()
        if item in items: 
         total +=items[item]
         print ("total: " , items[item] ) 
    except EOFError : break 

print("final total = " , total)