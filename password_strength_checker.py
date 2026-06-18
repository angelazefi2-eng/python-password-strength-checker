# Get password from the user
password = input("Enter a password: ")

# Variables used for validation
has_uppercase = False
has_lowercase = False
has_digit = False
has_special = False

# Check each character
for char in password:

    if char.isupper():
        has_uppercase = True

    elif char.islower():
        has_lowercase = True

    elif char.isdigit():
        has_digit = True

    elif char in "!@#$%^&*":
        has_special = True

# Check password length
if len(password) < 8:
    print("Warning: Password must be at least 8 characters long.")

# Check uppercase letter
if has_uppercase == False:
    print("Warning: Password must contain an uppercase letter.")

# Check lowercase letter
if has_lowercase == False:
    print("Warning: Password must contain a lowercase letter.")

# Check digit
if has_digit == False:
    print("Warning: Password must contain a digit.")

# Check special character
if has_special == False:
    print("Warning: Password must contain a special character.")

# Check if password is strong
if len(password) >= 8 and has_uppercase and has_lowercase and has_digit and has_special:
    print("Password is strong.")