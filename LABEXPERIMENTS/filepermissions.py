

import os

filename = input("Enter filename: ")

if os.path.exists(filename):
    print("File exists.")

    print("Readable:", os.access(filename, os.R_OK))
    print("Writable:", os.access(filename, os.W_OK))
    print("Executable:", os.access(filename, os.X_OK))

else:
    print("File does not exist.")
