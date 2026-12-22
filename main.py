import secrets
import string

def print_error(err):
    print(f"\nInvalid input: {err}\n")

def get_pw_type():
    print("[1] Random letters")
    print("[2] Random everything")
    print("[3] Random words\n")

    pw_type = input("Enter password type: ")
    if not pw_type.isdigit():
        while not pw_type.isdigit():
            print_error("Only put in a number.")
            pw_type = input("Enter password type: ")
    else:
        pw_type = int(pw_type)

        if pw_type >= 1 and pw_type <= 3:
            return pw_type
        else:
            while pw_type < 1 and pw_type > 3:
                print_error("Only put a number between 1 - 3.")
                pw_type = input("Enter password type: ")

def get_pw_length():
    min_length = 6

    pw_length = input("Enter password length: ")
    if not pw_length.isdigit():
        while not pw_length.isdigit():
            print_error("Please put in numbers.")
            pw_length = input("Enter password length: ")
    elif int(pw_length) < min_length:
        while int(pw_length) < min_length:
            print_error(f"The minimum this program can do is {min_length} characters.")
            pw_length = input("Enter password length: ")

    return int(pw_length)

print("\nPassword Generator by Cachy!\n")

while True:
    pw_type = get_pw_type()
    print("\nPassword type: " + str(pw_type) + "\n")

    pw_length = get_pw_length()
    print("\nPassword length: " + str(pw_length) + "\n")

    if pw_type == 1:
        bank = string.ascii_letters
    elif pw_type == 2:
        bank = string.ascii_letters + string.digits + string.punctuation
    elif pw_type == 3:
        with open("wordlist.txt") as wordlist:
            bank = [word.strip() for word in wordlist.read().split(", ") if word.strip()]
    else:
        print("There's no option of that number.")
        continue

    separator = "" if pw_type < 3 else "-"
    password = separator.join(secrets.choice(bank) for _ in range(pw_length))

    print("Here's your password")
    print("-" * (len(password) + 2))
    print(password)
    print("-" * (len(password) + 2) + "\n")

    cont_program = input("Generate another password? [y/n]: ").strip().lower()
    if cont_program == "n":
        break
    elif cont_program != "n" and cont_program != "y":
        while cont_program != "n" and cont_program != "y":
            print_error("Either put y or n.")
            cont_program = input("\nGenerate another password? [y/n]: ").strip().lower()
