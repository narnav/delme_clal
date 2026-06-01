users=[]

def showAll():
    print("---------------")
    for user in users:
        print(f" user name is: {user} ")    
    print("---------------")

def menu():
    print ("1 - Exit")
    print ("2 - show all contacts")
    print ("3 - add a new contact")
    return int( input("please select from the menu"))

if __name__ == "__main__":
    while True:
        userSelection =menu()
        if userSelection == 1: exit() #exit
        if userSelection == 2: showAll() # print all names
        if userSelection == 3: users.append(input("Your name?")) # add new contact