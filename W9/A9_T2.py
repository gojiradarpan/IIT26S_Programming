########################################################
# Task A9_T2
# Developer Darpan Bhandari
# Date 2026-12-02
########################################################

import sys

def main():
    print("Program starting.")
    code = int(input("Insert exit code(0-255): "))
    if code == 0:
        print("Clean exit")
    else:
        print("Error code")
    sys.exit(code)

main()