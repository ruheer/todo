from pathlib import Path #module for reading and writing txt files
import numpy as np #module for array
import shutil #module for copying file to file
import os #module needed to delete buffer
    
    
header = "[id] Task" #defines the heather of each file

    
path_main = Path("task.txt") #defines file path of main file
path_buffer = Path("buffer.txt") #defines file path of buffer file (needed for delete function)
path_archive = Path("archive.txt") #defines file path of archive file
path_help = Path("help.txt") #defines file path of help file



def start(dpath): #function to create the file with header
    if dpath.exists():
        pass
    else:
        with dpath.open("w") as f:
            print(header, file=f)


def help():
    lines = path_help.read_text().splitlines()
    for line in lines:
        print(line)
def read():      
    start(path_main) 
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
    start(path_archive)
    lines = path_archive.read_text().splitlines()  #generates list with all lines as items
    ar = np.array(lines) #converts list to array  
    index = 0
    for line in lines:
         
        if index == 0:
            print(line)
        else:
            print("[",index,"]", line)
        index = index+1
            
def delete(r_path):
    lines = r_path.read_text().splitlines()  #generates list with all lines as items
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
    shutil.copy(path_buffer,r_path)
    os.remove(path_buffer)
        
            
            
def write():
    start(path_main) 
    task = input("What is the Task you want to add?: ")
        
    with path_main.open("a") as f:
        print(task, file=f)
            
def archive(): #function to archive things instead of deleting them (dk when this should be usefull but I like it)
    start(path_archive)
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
    
def clear_archive():
    with path_archive.open("w") as f:
        print(header, file=f)
        
def remove_archive():
    lines = path_archive.read_text().splitlines()  #generates list with all lines as items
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
    shutil.copy(path_buffer,path_archive)
    os.remove(path_buffer)
        
             
     

            
