########################################################
# Task A9_T1
# Developer Darpan Bhandari
# Date 2026-12-02
########################################################

def ask_user():
    total = 0
    while True:
        try:
            text = input("Insert a floating-point value (0 to stop): ")
            floating_num = float(text)
            if floating_num == 0:
                break
            total += floating_num
        except ValueError:
            print(f"Error! '{text}' couldn't be converted to float.")
            continue
    return total

def main():
    print("Program starting.\n")
    final_sum = ask_user()
    print()
    print("Final sum is {:.2f}".format(final_sum))
    print("Program ending.")
main()