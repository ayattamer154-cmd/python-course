def dollars ():
    dollars =change1(input (" meal price : "))
    precent =change2(input ( "what is the present of tip:  "))
    print("tip =" , dollars*precent*0.01)

def change1 (d):
     return float (d.replace("$" , " "))
def change2 (p): 
     return float (p.replace("%" , " ")) 
dollars()