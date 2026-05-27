import random
letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!@#$%^&*()-+"
def generate_password(length): 
    password = "" 
    for i in range(length): 
        char_type = random.choice(["letter", "number", "symbol"]) 
        if char_type == "letter": 
            password += random.choice(letters) 
        elif char_type == "number": 
            password += random.choice(numbers) 
        else: 
            password += random.choice(symbols) 
    return password
password_length = int(input("Enter the desired password length: "))
generated_password = generate_password(password_length)
print(f"Generated password: {generated_password}")
                                                                        