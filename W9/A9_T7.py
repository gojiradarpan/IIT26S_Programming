########################################################
# Task A9_T7
# Developer Darpan Bhandari
# Date 2026-12-06
########################################################


import sys
import os

def showHelp() -> None:
    print("[USAGE] python A9_T7.py src_file dst_file")
    return None

def copyFile(PSrcFile: str, PDstFile: str) -> None:
    print('Copying file "{}" to "{}".'.format(PSrcFile, PDstFile))
    Proceed = False
    if os.path.exists(PDstFile):
        print('Destination file "{}" already exists.'.format(PDstFile))
        Answer = input("Do you want to overwrite it? (y/n): ")
        if Answer == "y":
            Proceed = True
    else:
        Proceed = True

    if Proceed:
        try:
            SrcFile = open(PSrcFile, "r")
            Content = SrcFile.read()
            SrcFile.close()

            DstFile = open(PDstFile, "w")
            DstFile.write(Content)
            DstFile.close()
        except Exception:
            print('Couldn\'t copy "{}" to "{}".'.format(PSrcFile, PDstFile))
            print("Exiting program.")
            sys.exit(-1)
    return None


def main() -> None:
    print("Program starting.")

    if len(sys.argv) == 3:
        SrcFile = sys.argv[1]
        DstFile = sys.argv[2]
        print('Source file "{}"'.format(SrcFile))
        print('Destination file "{}"'.format(DstFile))
        copyFile(SrcFile, DstFile)
    else:
        print("Invalid amount of arguments.")
        showHelp()

    print("Program ending.")
    return None


main()