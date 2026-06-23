from pathlib import Path #module for reading and writing txt files
import numpy as np #module for array
import shutil #module for copying file to file
import os #module needed to delete buffer
    
def expenses():   
    
    path_main = Path("expense.txt") #defines file path of main file
    path_buffer = Path("buffer.txt") #defines file path of buffer file (needed for delete function)
    path_archive = Path("archive.txt") #defines file path of archive file
    
    def read():       
        lines = path_main.read_text().splitlines()  #generates list with all lines as items
        ar = np.array(lines) #converts list to array  
        index = 0
        for line in lines:
            
            if index == 0:
                print(line)
            else:
                print("[",index,"]", line)
            index = index+1
    def read_archive():
        lines = path_archive.read_text().splitlines()  #generates list with all lines as items
        ar = np.array(lines) #converts list to array  
        index = 0
        for line in lines:
            
            if index == 0:
                print(line)
            else:
                print("[",index,"]", line)
            index = index+1
            
    def delete():
        lines = path_main.read_text().splitlines()  #generates list with all lines as items
        ar = np.array(lines) #converts list to array  
        nbr_ln = int(input("which line to you want to delete?: "))
        index = 0
        for line in lines:
            if index == nbr_ln:
                pass
            else:
                with path_buffer.open("a") as b:
                    print(line, file=b)
            index = index + 1
        shutil.copy(path_buffer,path_main)
        os.remove(path_buffer)
        
            
            
    def write():
        date = input("Please enter the Date of the expense in the format dd.mm.yy: ")
        expense = input("Please enter the amount here: ")
        type = input("Please input the sign of the currency: ")
        
        text_input = date + " | " + expense + type
        
        with path_main.open("a") as f:
            print(text_input, file=f)
            
    def archive(): #function to archive things instead of deleting them (dk when this should be usefull but I like it)
        lines = path_main.read_text().splitlines()  #generates list with all lines as items
        ar = np.array(lines) #converts list to array  
        nbr_ln = int(input("which line to you want to delete?: "))
        index = 0
        for line in lines:
            if index == nbr_ln:
                with path_archive.open("a") as a: # a=archive file
                    print(line, file=a)
                pass
            else:
                with path_buffer.open("a") as b: #b=buffer file
                    print(line, file=b)
            index = index + 1
        shutil.copy(path_buffer,path_main)
        os.remove(path_buffer)
        
             
     
    running = 0
    while running == 0:
        user_input = input("to add an expense type create, to show expenses type show: ").strip().lower() #.stript() removes all whitespaces and .lower turns everything into lowercaseletters.
        if user_input in ("create", "c"): #if you write it like this, it checks if this is exactly like this in the input and not  just part of the input
            write()
        elif user_input in ("show", "s"):
            read()
        elif user_input in ("exit", "e"):
            running = 1
        elif user_input in ("delete", "d"):
            delete()
        elif user_input in ("archive", "a"):
            archive()
        elif user_input in ("show_archive", "sa"):
            read_archive()
        else:
            print("I am sorry but I couldn't understand you")
            
