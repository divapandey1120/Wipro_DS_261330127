import sys
import os

if len(sys.argv) < 2:
    print("Usage: python 2_welcome_msg.py <welcome message>")
    sys.exit(1)

script_name = os.path.basename(sys.argv[0])

welcome_message = " ".join(sys.argv[1:])

print(f"{welcome_message} {script_name}")
