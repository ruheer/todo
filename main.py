from components import * #all funktions are in here


running = 1


while running == 1:
    user_input = input("What do you want to do? ")
    print(user_input)
    if user_input == "exit":
        running = 0
    elif user_input == "expenses":
        expenses()