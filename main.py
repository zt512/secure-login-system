from auth import register, login

def menu():
    while True:
        print("\n=== Secure Login System ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            u = input("Username: ")
            p = input("Password: ")
            print(register(u, p))

        elif choice == "2":
            u = input("Username: ")
            p = input("Password: ")
            print(login(u, p))

        elif choice == "3":
            break

menu()