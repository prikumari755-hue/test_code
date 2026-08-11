import random
import string
import os

FILE_NAME = "passwords.txt"

# -------------------------------
# Generate Strong Password
# -------------------------------
def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


# -------------------------------
# Save Password
# -------------------------------
def save_password():
    website = input("Enter Website Name: ")
    username = input("Enter Username/Email: ")
    password = input("Enter Password: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{website}|{username}|{password}\n")

    print("\nPassword Saved Successfully!\n")


# -------------------------------
# View All Passwords
# -------------------------------
def view_passwords():
    if not os.path.exists(FILE_NAME):
        print("\nNo passwords saved yet.\n")
        return

    print("\n------ Saved Passwords ------")
    with open(FILE_NAME, "r") as file:
        data = file.readlines()

        if not data:
            print("No passwords found.")
        else:
            for line in data:
                website, username, password = line.strip().split("|")
                print(f"\nWebsite : {website}")
                print(f"Username: {username}")
                print(f"Password: {password}")


# -------------------------------
# Search Password
# -------------------------------
def search_password():
    if not os.path.exists(FILE_NAME):
        print("\nNo password file found.\n")
        return

    search = input("Enter Website Name: ")

    found = False

    with open(FILE_NAME, "r") as file:
        for line in file:
            website, username, password = line.strip().split("|")

            if website.lower() == search.lower():
                print("\nPassword Found!")
                print("Website :", website)
                print("Username:", username)
                print("Password:", password)
                found = True
                break

    if not found:
        print("\nPassword not found.\n")


# -------------------------------
# Generate Password
# -------------------------------
def create_password():
    password = generate_password()
    print("\nGenerated Strong Password:")
    print(password)


# -------------------------------
# Main Menu
# -------------------------------
while True:

    print("\n========== PASSWORD MANAGER ==========")
    print("1. Save Password")
    print("2. View Passwords")
    print("3. Search Password")
    print("4. Generate Strong Password")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        save_password()

    elif choice == "2":
        view_passwords()

    elif choice == "3":
        search_password()

    elif choice == "4":
        create_password()

    elif choice == "5":
        print("\nThank You for Using Password Manager!")
        break

    else:
        print("\nInvalid Choice! Please Try Again.")