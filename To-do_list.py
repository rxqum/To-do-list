notelist = []
def notes():
    print("----Your notes----")
    for i in notelist:
        print(i)
    menu()

def addnote():
    note = input("What do you want to add?: ")
    if not note == "":
        notelist.append(note)
        print("The note was successfully added!")
        menu()
    else:
        print("You can't add a blank note")
        menu()

def removenote():
    print("Type the number of the note you want to remove")
    note_index = 1
    for n in notelist:
        print(f"{note_index}. {n}")
        note_index += 1
    notremove = float(input("Type the number: "))
    if notremove == 1:
        notelist.pop(0)
        print("Successfully removed!")
        menu()
    elif notremove == 2:
        notelist.pop(1)
        print("Successfully removed!")
        menu()
    elif notremove == 3:
        notelist.pop(2)
        print("Successfully removed!")
        menu()

    elif notremove == 4:
        notelist.pop(3)
        print("Successfully removed!")
        menu()
    elif notremove == 5:
        notelist.pop(4)
        print("Successfully removed!")
        menu()
    elif notremove == 6:
        notelist.pop(5)
        print("Successfully removed!")
        menu()
    elif notremove == 7:
        notelist.pop(6)
        print("Successfully removed!")
        menu()
    elif notremove == 8:
        notelist.pop(7)
        print("Successfully removed!")
        menu()
    elif notremove == 9:
        notelist.pop(8)
        print("Successfully removed!")
        menu()
    elif notremove == 10:
        notelist.pop(9)
        print("Successfully removed!")
        menu()
    elif notremove == 11:
        notelist.pop(10)
        print("Successfully removed!")
        menu()
    else:
        print("Unknow error")
        menu()



def menu():
    print("'1' To see your notes")
    print("'2' To add a note")
    print("'3' To remove a note")
    print("'4' To leave")
    choice = input("Enter your choice: ")
    if choice == "1":
        notes()
    elif choice == "2":
        addnote()
    elif choice == "3":
        removenote()
    elif choice == "4":
        pass
    else:
        print("Invalid choice")
        menu()

if __name__ == "__main__":
    menu()