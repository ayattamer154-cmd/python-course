while True: 
    try: 
        fraction=input("fraction: ")
        x, y = fraction.split("/")  
        num1=int(x) 
        num2=int(y) 
        if 0.99 > num1/num2 > 0.01 : 
            print (f"{round((num1/num2)*100)}%") 
            break
        elif 1>=num1/num2>= 0.99 :
            print("F")
            break   
        elif 0.01>= num1/num2>=0 : 
            print("E" )
            break
        pass
    except (ValueError , ZeroDivisionError) : 
        pass 