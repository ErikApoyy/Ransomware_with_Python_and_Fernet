#!/usr/bin/env python3

import os
from cryptography.fernet import Fernet, InvalidToken
from pathlib import Path

#Check if the key exists or not
key_path = Path("the_key.key")

if not key_path.exists():
	print("Key file 'the_key.key' is missing. Cannot proceed with decryption")
	exit(1)

with open (key_path, "rb") as key_file:
	secretkey = key_file.read()

fernet = Fernet(secretkey)

# Get all the files
files = []

for file in os.listdir():
	if file in ("c_malware.py", "malware.py", "the_key.key", "decryptor.py"):
		continue #Skipping the malware file
	if os.path.isfile(file): #This will only encrypt file, ignoring directory
		files.append(file)

#Check if any file decrypted or not
any_decrypted = False

#Decryption start
for file in files:
	with open(file, "rb") as thefile:
		contents = thefile.read()

	try:
		contents_decrypted = fernet.decrypt(contents)
		with open(file, "wb") as thefile:
			thefile.write(contents_decrypted)
		print(f"{file} decrypted")
		any_decrypted = True
	except InvalidToken:
		print(f"{file} is not encrypted. Skipping this file")

#Decryption end
if any_decrypted:
	print("All files have been decrypted")
else:
	print("No files need to be decrypted")
