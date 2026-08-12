from components import * #all funktions are in here

running = 0
print("for help, type help")
while running == 0:
    amount = count()
    print("you have ",amount," tasks left")
    user_input = input("What do you want to do?: ").strip().lower() #.stript() removes all whitespaces and .lower turns everything into lowercaseletters.
    if user_input in ("create", "c"): #if you write it like this, it checks if this is exactly like this in the input and not  just part of the input
        write()
    elif user_input in ("show", "s"):
        read(path_main)
    elif user_input in ("remove", "r"):
        delete(path_main)
    elif user_input in ("done", "d"):
        archive()
    elif user_input in ("show_archive", "sa"):
        read(path_archive)
    elif user_input in ("clear_archive", "ca"):
        clear_archive()
    elif user_input in ("remove_archive", "ra"):
        delete(path_archive)
    elif user_input in ("help", "h"):
        help()
    elif user_input in ("exit", "e"):
        running = 1
    elif user_input in ("lists"):
        lists()
    else:
        print("I am sorry but I couldn't understand you")
