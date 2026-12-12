def main () :
    greeting = input (" greating :  ").upper().strip()  
    print(coin (greeting), "$")

def coin (greeting) :
    match greeting :
        case g if g.startswith("HELLO") : return 0
        case g if g.startswith('H') : return 20
        case _ : return 100

if __name__ == "__main__" :
    main() 