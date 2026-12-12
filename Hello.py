# Type conversion in Python
birth_year = int(input("Enter your birth year: "))
age = 2026 - birth_year  # Convert the input string to an integer
print(f"You are {age} years old.")

# Creating a password checker
username = input("Enter your username: ")
password = input("Enter your password: ")
password_length = len(password)  # Get the length of the password
hidden_password = '*' * password_length  # Create a hidden version of the password
print(f"Username: {username}")
print(f"Password: {hidden_password}")  # Display the hidden password

#input function
name = input("Enter your name:")
print(f"Hello {name}")
fav1 = input("What is your favorite animal:")
fav2 = input("What is your favorite color:")
fav3 = input("What is your favorite number:")
print(f"Do you want a {fav2} {fav1} with {fav3} legs?")
