# Task 2: Password Strength Checker
# Topics: Strings, Conditions & Functions
# Write check_password(password) to check whether a password has at least 8 characters, an uppercase
# letter, a lowercase letter, and a digit. Return a suitable strength message

userPassword=input("Enter your password: ")

def checkPassword(password):
    has_length=len(userPassword)>=8
    has_digit=False
    has_uppercase=False
    has_lowercase=False

    for char in password:
        if char.isupper():
            has_uppercase=True
        elif char.islower():
            has_lowercase=True
        elif char.isdigit():
            has_digit=True
    
    if has_uppercase and has_lowercase and has_length and has_digit:
        return "Strong Password"
    else:
        return "weak password, Enter a strong password "


submit=checkPassword(userPassword)

print(submit)