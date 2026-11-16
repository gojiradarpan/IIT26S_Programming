def nameCount(filename):
    count = 0
    file = open(filename, "r", encoding="UTF-8")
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
    file = open(filename, "r", encoding="UTF-8")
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
    file = open(filename, "r", encoding="UTF-8")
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

def averageName(filename):          #this function could do both name count and average name but i have decided to make functions for all 4
    totalChar = 0
    count = 0
    file = open(filename, "r", encoding="UTF-8")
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
    print(f"Shortest name - {shortest} chars")

    longest = longestName(filename)
    print(f"Longest name - {longest} chars")

    average = averageName(filename)
    print("Average name - {:.2f} chars".format(average))
    print("#### REPORT END ####")
    print("Program ending.")

main()