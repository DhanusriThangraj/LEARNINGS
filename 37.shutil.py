shutil means Shell Utilities.

In Python, shutil is a built-in module used to perform high-level file and directory operations.

In simple words, it helps you copy, move, delete, and manage files and folders.
1. Common functions in shutil
Function	Purpose
shutil.copy()	Copies a file
shutil.copy2()	Copies a file along with its metadata
shutil.move()	Moves a file or directory
shutil.rmtree()	Deletes an entire directory and its contents
shutil.copytree()	Copies an entire directory
shutil.disk_usage()	Shows disk space usage

2. Example
import shutilshutil.copy("data.txt", "backup.txt")



What happens?
1. Python looks for data.txt.
2. It creates a copy.
3. The copied file is named backup.txt.
3. Connection with Linux
Think about these Linux commands:
Linux command	Python equivalent
cp	shutil.copy()
mv	shutil.move()
rm -r	shutil.rmtree()

4. Is shutil a keyword?
No!
- shutil is a Python standard library module.
- It is not a keyword.
- You need to import it before using it.
import shutil



Remember: shutil = Python module for file and directory management.
