
import os
import platform
import getpass
import sys

print("SYSTEM INFORMATION")

print("Operating System:", platform.system())
print("OS Version:", platform.version())
print("Username:", getpass.getuser())
print("Python Version:", sys.version)
print("Computer Name:", platform.node())
