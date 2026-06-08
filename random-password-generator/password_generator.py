import string
import secrets
import math

def get_password_length():
    while True:
        try:
            length = int(input("Enter password length (8-128 characters): "))
            
            if length < 8:
                print("Password must be at least 8 characters")
                continue
            if length > 128:
                print("Password cannot be more than 128 characters")
                continue
            
            return length
            
        except ValueError:
            print("Please enter a valid number")

def build_character_pool():
    return string.ascii_letters + string.digits

def generate_password(length, char_pool):
    password_list = [secrets.choice(char_pool) for _ in range(length)]
    password = ''.join(password_list)
    return password

def calculate_password_strength(length, pool_size):
    entropy = length * math.log2(pool_size)
    return entropy

def check_if_secure(length, entropy):
    minimum_strength = 50
    
    print(f"\nPassword Details:")
    print(f"Length: {length} characters")
    print(f"Strength: {entropy:.2f} bits")
    
    if entropy >= minimum_strength:
        print("Status: SECURE")
        return True
    else:
        print("Status: WEAK")
        return False

def main():
    print("PASSWORD GENERATOR")
    print("=" * 40)
    
    password_length = get_password_length()
    
    char_pool = build_character_pool()
    
    generated_password = generate_password(password_length, char_pool)
    
    entropy = calculate_password_strength(password_length, len(char_pool))
    is_secure = check_if_secure(password_length, entropy)
    
    print("\n" + "=" * 40)
    print(f"Your Password: {generated_password}")
    print("=" * 40)

if __name__ == "__main__":
    main()