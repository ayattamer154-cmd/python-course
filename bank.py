greeting = input (" greating :  ").upper().strip()  
match greeting :
    case g if g.startswith("HELLO") : print("0$")
    case g if g.startswith('H') : print("20$") 
    case _ : print (" 100$")