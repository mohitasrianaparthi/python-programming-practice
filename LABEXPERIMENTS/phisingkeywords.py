
email = input("Enter email content: ").lower()

keywords = ["urgent", "verify account",
            "click here", "password",
            "free prize"]

found = []

for word in keywords:
    if word in email:
        found.append(word)

if found:
    print("Possible phishing email detected!")
    print("Suspicious keywords:", found)
else:
    print("No common phishing keywords detected.")

