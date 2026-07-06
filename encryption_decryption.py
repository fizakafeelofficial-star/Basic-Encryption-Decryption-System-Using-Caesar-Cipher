# ==========================================================
# DecodeLabs Internship Project 2
# Title : Basic Encryption & Decryption Using Caesar Cipher
# Author: Your Name
# Language: Python
# ==========================================================

import os


# ----------------------------------------------------------
# Function to clear screen
# ----------------------------------------------------------
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


# ----------------------------------------------------------
# Display Menu
# ----------------------------------------------------------
def display_menu():
    print("=" * 55)
    print("      BASIC ENCRYPTION & DECRYPTION SYSTEM")
    print("=" * 55)
    print("1. Encrypt Message")
    print("2. Decrypt Message")
    print("3. Exit")
    print("=" * 55)


# ----------------------------------------------------------
# Get Valid Shift Key
# ----------------------------------------------------------
def get_shift():
    while True:
        try:
            shift = int(input("Enter Shift Key (1-25): "))

            if 1 <= shift <= 25:
                return shift
            else:
                print("Shift key must be between 1 and 25.\n")

        except ValueError:
            print("Invalid input! Please enter a number.\n")


# ----------------------------------------------------------
# Encrypt Function
# ----------------------------------------------------------
def encrypt(text, shift):
    encrypted = ""

    for char in text:

        if char.isupper():
            encrypted += chr((ord(char) - 65 + shift) % 26 + 65)

        elif char.islower():
            encrypted += chr((ord(char) - 97 + shift) % 26 + 97)

        else:
            encrypted += char

    return encrypted


# ----------------------------------------------------------
# Decrypt Function
# ----------------------------------------------------------
def decrypt(text, shift):
    decrypted = ""

    for char in text:

        if char.isupper():
            decrypted += chr((ord(char) - 65 - shift) % 26 + 65)

        elif char.islower():
            decrypted += chr((ord(char) - 97 - shift) % 26 + 97)

        else:
            decrypted += char

    return decrypted


# ----------------------------------------------------------
# Print Result
# ----------------------------------------------------------
def display_result(title, original, result, shift):

    print("\n" + "=" * 55)
    print(title.center(55))
    print("=" * 55)

    print(f"Original Message : {original}")
    print(f"Shift Key        : {shift}")

    if "Encrypt" in title:
        print(f"Encrypted Text   : {result}")
    else:
        print(f"Decrypted Text   : {result}")

    print("=" * 55 + "\n")


# ----------------------------------------------------------
# Continue Program
# ----------------------------------------------------------
def continue_program():
    while True:
        choice = input("Do you want to perform another operation? (Y/N): ").strip().upper()

        if choice in ["Y", "N"]:
            return choice == "Y"

        print("Please enter Y or N.")


# ----------------------------------------------------------
# Main Program
# ----------------------------------------------------------
def main():

    while True:

        clear_screen()
        display_menu()

        choice = input("Enter your choice (1-3): ")

        if choice == "1":

            message = input("\nEnter Message to Encrypt: ")

            if message.strip() == "":
                print("Message cannot be empty.")
                input("\nPress Enter to continue...")
                continue

            shift = get_shift()

            encrypted_text = encrypt(message, shift)

            display_result(
                "Encryption Successful",
                message,
                encrypted_text,
                shift
            )

            if not continue_program():
                break

        elif choice == "2":

            message = input("\nEnter Message to Decrypt: ")

            if message.strip() == "":
                print("Message cannot be empty.")
                input("\nPress Enter to continue...")
                continue

            shift = get_shift()

            decrypted_text = decrypt(message, shift)

            display_result(
                "Decryption Successful",
                message,
                decrypted_text,
                shift
            )

            if not continue_program():
                break

        elif choice == "3":

            print("\nThank you for using the Encryption & Decryption System.")
            print("Goodbye!")
            break

        else:

            print("\nInvalid choice!")
            input("Press Enter to continue...")


# ----------------------------------------------------------
# Run Program
# ----------------------------------------------------------
if __name__ == "__main__":
    main()