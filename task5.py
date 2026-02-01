CORRECT_USERNAME = "python"
CORRECT_PASSWORD = "rules"
MAX_ATTEMPTS = 5
attempts = 0

while attempts < MAX_ATTEMPTS:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == CORRECT_USERNAME and password == CORRECT_PASSWORD:
        print("Welcome")
        break
    else:
        print("Incorrect username or password. Try again.")
        attempts += 1

if attempts == MAX_ATTEMPTS:
    print("Access denied")