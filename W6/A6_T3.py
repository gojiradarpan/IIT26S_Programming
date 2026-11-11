def readFile(source):
    content = ""
    file1 = open(source, "r")
    while True:
        line1 = file1.readline()
        if len(line1) == 0:
            break
        content += line1
    file1.close()
    return content

def writeFile(destination, content):
    file2 = open(destination, "w")
    file2.write(content)
    file2.close()

def main():
    print("Program starting.")
    print("This program can copy a file.")
    source = input("Insert source filename: ")
    destination = input("Insert destination filename: ")
    print(f"Reading file '{source}' content.")

    content = readFile(source)
    

    print("File content ready in memory.")
    print(f"Writing content into file '{destination}'.")

    writeFile(destination, content)

    print("Copying operation complete.")
    print("Program ending.")
main()