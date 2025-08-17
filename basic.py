import random
import string

def generate_password(length=12, use_letters=True, use_numbers=True, use_symbols=True):
    """Generate a random password with specified criteria"""
    characters = ""
    
    if use_letters:
        characters += string.ascii_letters
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation
    
    if not characters:
        print("Error: At least one character type must be selected")
        return None
    
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def get_yes_no_input(prompt):
    """Get yes/no input from user"""
    while True:
        response = input(prompt + " (y/n): ").lower()
        if response in ['y', 'n']:
            return response == 'y'
        print("Please enter 'y' or 'n'")

def main():
    print("Random Password Generator")
    print("------------------------")
    
    while True:
        try:
            length = int(input("Enter password length (8-64): "))
            if not 8 <= length <= 64:
                print("Length must be between 8 and 64")
                continue
                
            use_letters = get_yes_no_input("Include letters?")
            use_numbers = get_yes_no_input("Include numbers?")
            use_symbols = get_yes_no_input("Include symbols?")
            
            password = generate_password(length, use_letters, use_numbers, use_symbols)
            if password:
                print(f"\nGenerated Password: {password}\n")
            
            if input("Generate another? (y/n): ").lower() != 'y':
                break
                
        except ValueError:
            print("Please enter a valid number")

if __name__ == "__main__":
    main()