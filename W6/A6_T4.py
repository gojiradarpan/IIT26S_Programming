def nameCount(filename):
    count = 0
    file = open(filename)
    while True:
        line = file.readline()
        if len(line) > 0:
            name = line.strip()
            if name != "":
                count+=1
        else:
            break
    file.close()
    return count

def shortestName(filename):
    shortest = None
    file = open(filename)
    while True:
        line = file.readline()
        if len(line) > 0:
            name = line.strip()
            if name != "":
                if shortest is None or len(name) < shortest:
                    shortest = len(name)
        else:
            break
    file.close()
    return shortest

def longestName(filename):
    longest = None
    file = open(filename)
    while True:
        line = file.readline()
        if len(line) > 0:
            name = line.strip()
            if name != "":
                if longest is None or len(name) > longest:
                    longest = len(name)
        else:
            break
    file.close()
    return longest

def averageName(filename):
    totalChar = 0
    count = 0
    file = open(filename, "r")
    while True:
        line = file.readline()
        if len(line) > 0:
            name = line.strip()
            if name != "":
                totalChar += len(name)
                count+=1
        else:
            break
    file.close()
    average = totalChar / count
    return average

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

    shortest = shortestName(filename)
    print(f"Shortest name - {shortest}")

    longest = longestName(filename)
    print(f"Longest name - {longest}")

    average = averageName(filename)
    print("Average name - {:.2f}".format(average))
    print("#### REPORT END ####")
    print("Program ending.")

main()