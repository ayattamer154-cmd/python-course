answer = input("what is the answer to the greet question of life , the university ,  and everything ?  ").upper()
match answer : 
    case "42" |"FORTY-TWO" |"FORTY TWO" : 
        print("yes")
    case _ : 
        print ("no")    