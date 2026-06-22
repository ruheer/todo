import os
import requests

# a simple function to track expense.
def expenses():
    def checkExistence():
        if os.path.exists("expense.txt"):
            pass
        else:
            file = open("expense.txt", 'w')
            file.close()
    def appendNew():
        file = open("expense.txt", 'a')

        print()

        date = input("Please enter the Date of the expense in the format dd.mm.yy: ")
        expense = input("Please enter the amount here: ")
        type = input("Please input the sign of the currency: ")

        print()

        data =  date + " | " + expense + type + "\n"

        print()
        print()
        
        file.write(data)
        file.write("---------------------------------\n")
      
        file.close
    def readNotes():
        file = open('expense.txt', 'r')
        content = file.read()
        file.close()
        print(content)
    checkExistence()
    running = 0
    while running == 0:
        usrin = input("Do you want to create one or find one? ").strip().lower() #.stript() removes all whitespaces and .lower turns everything into lowercaseletters.
        if usrin in ("create", "c"): #if you write it like this, it checks if this is exactly like this in the input and not  just part of the input
            appendNew()
        elif usrin in ("find", "f"):
            readNotes()
        elif usrin in ("exit", "e"):
            running = 1
        else:
            print("I am sorry but I couldn't understand you")
