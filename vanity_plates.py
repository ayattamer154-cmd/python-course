def main () :
    plate = input ("vanity plate : ")
    if is_valid(plate): 
        print ("valid") 
    else : 
        print("invalid") 

def is_valid(p) : 
    if 6>= len(p) >= 2 and p[0:2].isalpha() and p.isalnum() : 
        for char in p : 
            if char.isdigit(): 
                index = p.index(char) 
                if p[index: ].isdigit() and char != "0" : 
                    return True 
                else : return False  
    return True 
if __name__ == "__main__" :
    main()