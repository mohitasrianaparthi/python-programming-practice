
attempts = 0

while True:
    try:
        attempts = int(input("Enter number of login attempts: "))

        if attempts < 0:
            print("Enter a positive number.")
        else:
            print("Number of attempts:", attempts)
            break

    except ValueError:
        print("Invalid input! Please enter numbers only.")
