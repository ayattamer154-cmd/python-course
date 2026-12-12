import statistics
def main () : 
 item =[]
 amounts=[]
 total = 0
 while True : 
    name = input("expense name(s to stop) : ").strip().lower()
    if name=="s":
      break
    try:
       amount =float(input("amount: ").strip().lower()) 
    except ValueError: 
      print("enter a number !!")
      continue
    total +=amount
    item.append({"name" :name , "amount" : amount })   
    amounts.append(amount)
 print(item)
 print ("total: " , total  )
 if amounts : 
   print("your average expenses:  " , round(statistics.mean(amounts), 2) )
main()