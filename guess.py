import random 
number = random.randint(1, 100) 
print(number)
while True: 
    try:
        x = int(input("Guess the number ! (hint : between 1 :  100 ) : "))
        if number==x :
            print("CORRECT ! , you did great ")
            break
        elif number> x :
            print("CLOSE ENOUGH !, try again (hint : your guess is less than the number )")
        elif number < x : 
            print("CLOSE ENOUGH !, try again (hint : your guess is greeter than the number )")
    except ValueError : 
        print("error!!")