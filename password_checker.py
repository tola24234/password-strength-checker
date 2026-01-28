import re
import hashlib

def check_strength(password):
    strength = 0
    remarks = []

    if len(password) >= 8:
        strength += 1
    else:
        remarks.append("Password should be at least 8 characters.")

    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        remarks.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        strength += 1
    else:
        remarks.append("Add at least one lowercase letter.")

    if re.search(r"[0-9]", password):
        strength += 1
    else:
        remarks.append("Add at least one number.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        remarks.append("Add at least one special character.")

    return strength, remarks

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def main():
    print("=== Password Strength Checker ===")
    password = input("Enter your password: ")

    strength, remarks = check_strength(password)
    hashed = hash_password(password)

    print("\nPassword Strength Result:")

    if strength <= 2:
        print("Strength: WEAK ❌")
    elif strength <= 4:
        print("Strength: MEDIUM ⚠️")
    else:
        print("Strength: STRONG ✅")

    if remarks:
        print("\nSuggestions:")
        for r in remarks:
            print("- " + r)

    print("\nHashed Password (SHA-256):")
    print(hashed)

if __name__ == "__main__":
    main()
