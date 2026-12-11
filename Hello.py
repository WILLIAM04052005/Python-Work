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

