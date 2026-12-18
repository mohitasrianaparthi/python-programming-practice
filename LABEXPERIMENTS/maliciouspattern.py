
user_input = input("Enter your input: ").upper()

if ("SELECT" in user_input or
    "DROP" in user_input or
    "--" in user_input):
    print("Warning! Suspicious input detected.")
else:
    print("Input is safe.")
