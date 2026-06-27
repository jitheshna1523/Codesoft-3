import random
import string8
print("================================")
print("      PASSWORD GENERATOR")
print("================================")
length = int(input("Enter the desired password length: "))
uppercase_letters = string.ascii_uppercase
lowercase_letters = string.ascii_lowercase
digits = string.digits
special_characters = string.punctuation
all_characters = (
    uppercase_letters +
    lowercase_letters +
    digits +
    special_characters
)
password = ""
for i in range(length):
    password += random.choice(all_characters)
print("\nGenerated Password:")
print(password)
print("\nPassword generated successfully!")