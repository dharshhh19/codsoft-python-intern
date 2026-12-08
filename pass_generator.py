import random
import string
def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password
print("===== PASSWORD GENERATOR =====")
while True:
    try:
        length = int(input("Enter password length (minimum 8): "))
        if length < 8:
            print("Password length must be at least 8!")
        else:
            password = generate_password(length)
            print("\nGenerated Password:", password)
            break
    except ValueError:
        print("Please enter a valid number!")
print("Password generated successfully!")