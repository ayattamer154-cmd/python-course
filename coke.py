amount_due = 50 
while amount_due >0 :
    print("amount due :" , amount_due) 
    coin =int(input ("coin : ")) 
    if coin in [25 , 10 , 5 ] : 
        print(amount_due - coin) 
        amount_due-= coin 

chane_owed = abs(amount_due) 
print("change owed : " , chane_owed) 
