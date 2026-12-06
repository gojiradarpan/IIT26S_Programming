########################################################
# Task A10_T5
# Developer Darpan Bhandari
# Date 2026-12-06
########################################################

def recursiveFactorial(PNum: int) -> int:
    if PNum <= 1: # Base case: 1! = 1
        return 1
    return PNum * recursiveFactorial(PNum - 1) # n! = n * (n - 1)!

def main() -> None:
    # 1. Initialize
    Num = 0
    # 2. Operate
    print("Program starting.")
    Num = int(input("Insert factorial: "))
    Result = recursiveFactorial(Num)
    # Build the "1*2*3..." text
    Parts = []
    for i in range(1, Num + 1):
        Parts.append(str(i))
    if len(Parts) == 0:
        Parts.append("1")
    print("Factorial {}!".format(Num))
    print("{} = {}".format("*".join(Parts), Result))
    # 3. Cleanup
    print("Program ending.")
    return None

main()
