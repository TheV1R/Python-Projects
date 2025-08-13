import string
import random

def generate_random_string():
    password_length = int(input("Enter the desired password length: "))

    if password_length < 4:
        raise ValueError("Password length should be at least 4 to include all character types.")

    # Character sets
    s1 = string.ascii_uppercase
    s2 = string.ascii_lowercase
    s3 = string.digits
    s4 = string.punctuation

    # Ensure at least one of each type
    password = [
        random.choice(s1),
        random.choice(s2),
        random.choice(s3),
        random.choice(s4),
    ]

    # Fill the rest randomly
    all_chars = s1 + s2 + s3 + s4
    password += random.choices(all_chars, k=password_length - 4)

    # Shuffle for randomness
    random.shuffle(password)

    print("Generated Password:", "".join(password))

generate_random_string()
    

    
    


