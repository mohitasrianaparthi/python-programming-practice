
   
password = input("Enter your password: ")

uppercase = 0
lowercase = 0
digits = 0
special = 0

for ch in password:
    if ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1
    elif ch.isdigit():
        digits += 1
    else:
        special += 1

if (len(password) >= 8 and uppercase > 0
    and lowercase > 0 and digits > 0 and special > 0):
    print("Strong Password")
elif len(password) >= 6:
    print("Medium Password")
else:
    print("Weak Password")
