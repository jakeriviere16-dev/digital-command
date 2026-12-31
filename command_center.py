print("================================")
print("     DIGITAL COMMAND CENTRE")
print("================================")

name = input("Enter your operator name: ")

print("\nWelcome,", name)

while True:
    print("\nMAIN MENU")
    print("1. View Mission")
    print("2. View Skills")
    print("3. Exit")

    choice = input("\nSelect an option: ")

    if choice == "1":
        print("\nMISSION: Master AI, technology and automation.")

    elif choice == "2":
        print("\nSKILLS:")
        print("- Python")
        print("- Artificial Intelligence")
        print("- Automation")

    elif choice == "3":
        print("\nCOMMAND CENTRE OFFLINE.")
        break

    else:
        print("\nInvalid selection. Try again.")
0

