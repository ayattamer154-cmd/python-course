import random
from pyfiglet import Figlet 
i =0 
while (i<5):
    ai = input("your statement : ") 
    f=Figlet() 
    font = random.choice(f.getFonts())
    f.setFont(font=font) 
    print(f.renderText(ai)) 
    i+=1