import random
import string
def generate_password():
    length = int(input("Please enter your desired password length:"))
    if length < 8:
        print("Password length must have at least 8 characters.")
        return
    uppercase = random.choice(string.ascii_uppercase)
    lowercase = random.choice(string.ascii_lowercase)
    number = random.choice(string.digits)
    special = random.choice("!@#$%^&*()_+-=[]{}|;:,.<>?")

    characters = [uppercase, lowercase, number, special]
   
    for _ in range(length - 4):
        all_characters = ( 
            string.ascii_uppercase + 
            string.ascii_lowercase + 
            string.digits + 
            "!@#$%^&*()_+-=[]{}|;:,.<>?" )
        characters.append(random.choice(all_characters))

    random.shuffle(characters)

    password = "".join(characters)
    return password
password = generate_password()

print("Generated Password:", password)

def check_strength (password):
    score = 0

    has_uppercase = False
    has_lowercase = False
    has_number = False
    has_special = False

    for char in password:
        if char.isupper():
            has_uppercase = True
        elif char.islower():
            has_lowercase = True
        elif char.isdigit():
            has_number = True
        else:
            has_special = True

    if len(password) >= 8:
        score += 1
    if has_uppercase:
        score += 1
    if has_lowercase:
        score += 1
    if has_number:
        score += 1
    if has_special:
        score += 1
        
    return score
print("Strength Score:", check_strength(password))