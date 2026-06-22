from pathlib import Path #module for reading and writing txt files
import numpy as np #module for array
    
def expenses():   
    path = Path("expense.txt") #defines file path
    if path.exists():       #checks if file exists
        pass
    else:
        print("File not found")
    
    
    def read():       
        lines = path.read_text().splitlines()  #generates list with all lines as items
        ar = np.array(lines) #converts list to array  
        index = 0
        for line in lines:
            
            if index == 0:
                print(line)
            else:
                print("[",index,"]", line)
            index = index+1
            
            
    def write():
        date = input("Please enter the Date of the expense in the format dd.mm.yy: ")
        expense = input("Please enter the amount here: ")
        type = input("Please input the sign of the currency: ")
        
        text_input = date + " | " + expense + type
        
        with path.open("a") as f:
            print(text_input, file=f)
             
     
    running = 0
    while running == 0:
        user_input = input("to add an expense type create, to show expenses type show: ").strip().lower() #.stript() removes all whitespaces and .lower turns everything into lowercaseletters.
        if user_input in ("create", "c"): #if you write it like this, it checks if this is exactly like this in the input and not  just part of the input
            write()
        elif user_input in ("show", "s"):
            read()
        elif user_input in ("exit", "e"):
            running = 1
        else:
            print("I am sorry but I couldn't understand you")
            
