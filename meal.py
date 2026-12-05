meal_time = input ("What time is it ? ")
x ,y = meal_time.split(":") 
houres = int (x)
minuts = float(y)/60  
total = houres+minuts
match total : 
    case _ if 8>=total>=7 : print('breakfast time')
    case _ if 12>=total>=13 : print("lunch time") 
    case _ if 18>=total>=19 : print("dinner time")