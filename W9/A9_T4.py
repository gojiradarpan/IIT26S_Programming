########################################################
# Task A9_T4
# Developer Darpan Bhandari
# Date 2026-12-02
########################################################


import sys

TEMP_MIN = -273.15
TEMP_MAX = 10000

def collectCelsius():
    try:
        celsius = input("Insert Celsius: ")
        float_celsius = float(celsius)
        return float_celsius
    except ValueError:
        print(f"could not convert string to float: '{celsius}'")
        print("Program ending.")
        sys.exit()

def main():
    print("Program starting.")
    float_celsius = collectCelsius()
    if float_celsius < TEMP_MIN or float_celsius > TEMP_MAX:
        print(f"{float_celsius} temperature out of range.")
    else:
        print(f"You inserted {float_celsius} °C")
    
    print("Program ending.")

main()