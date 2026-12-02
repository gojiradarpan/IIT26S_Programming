########################################################
# Task A9_T3
# Developer Darpan Bhandari
# Date 2026-12-02
########################################################

import sys

def read_file(PFilename):
    Row = []
    with open(PFilename, "r", encoding="UTF-8") as Filehandle:
        Data = Filehandle.readlines()
    for data in Data:
        Row.append(data.strip())
    return(Row)

def main():
    print("Program starting.")
    try:
        filename = input("Insert filename: ")
        Row = read_file(filename)
        print(f"## {filename} ##")
        for row in Row:
            print(row)
        print(f"## {filename} ##")
        print("Program ending.")
    except FileNotFoundError:
        print(f"Couldn\'t read file \"{filename}\".")
        sys.exit(1)

main()