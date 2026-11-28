import hashlib

password = input("Create a password: ")

# turn the password into a hash
hashed = hashlib.md5(password.encode()).hexdigest()
print("Your hash:", hashed)

# save the hash (not the password!) to a file
with open("password.txt", "w") as file:
    file.write(hashed)

print("Saved!")