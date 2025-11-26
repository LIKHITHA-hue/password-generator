import random
import string

print("Password Generator")

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for _ in range(length))
    return password

while True:
    try:
        length = int(input("Enter password length: "))
        if length <= 0:
            print("Length must be positive!")
            continue
    except ValueError:
        print("Please enter a valid number!")
        continue

    print("Generated password:", generate_password(length))

    again = input("Generate another? (yes/no): ").lower()
    if again != "yes":
        print("Goodbye dawg!")
        break
