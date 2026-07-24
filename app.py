import subprocess

user = input("Command: ")

subprocess.run(user, shell=True)
