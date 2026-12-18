
import os

# Get the folder containing this Python file
path = os.path.dirname(os.path.abspath(__file__))

# Create the complete file path
filename = os.path.join(path, "log.txt")

with open(filename, "r") as file:
    content = file.read().upper()

print("ERROR occurrences:", content.count("ERROR"))
print("WARNING occurrences:", content.count("WARNING"))
print("FAILED LOGIN occurrences:", content.count("FAILED LOGIN"))
