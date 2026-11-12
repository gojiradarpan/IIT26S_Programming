def nameCount(filename):
    count = 0
    file = open(filename)
    while True:
        line = file.readline()
        if len(line) > 0:
            if line.strip() != "":
                count += 1
        else:
            break
    file.close()
    return count

def main():
    print("Program starting.")
    print("This program analyses a list of names from a file.")
    filename = input("Insert filename to read: ")
    print(f'Reading names from "{filename}".')
    print("Analysing names...")
    print("Analysis complete!")
    print("#### REPORT BEGIN ####")
    count = nameCount(filename)
    print(f"Name count - {count}")
    print("#### REPORT END ####")
    print("Program ending.")



main()