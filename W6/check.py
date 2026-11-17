file = open("check.txt", "r")
line = file.readlines()
file.close()
print(line[-1].strip().split(";"))