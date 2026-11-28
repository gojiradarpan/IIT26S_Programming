import time

def show_options():
    print("Options:")
    print("1 - Set pause duration")
    print("2 - Activate pause")
    print("0 - Exit")

def main_task():
    duration = 0
    while True:
        show_options()
        choice = input("Your choice: ")
        if choice == "0":
            print("Program exiting.")
            break
        elif choice == "1":
            duration = float(input("Insert pause duration (s): "))
        elif choice == "2":
            if duration <= 0:
                print("Pause is not set.\nSet pause first.")
                continue
            print(f"Pausing for {duration:.2f} seconds.")
            time.sleep(duration)
            print("Unpaused.")
        else:
            print("Unknown opiton.")

def main():
    print("Program starting.")
    main_task()
    print("\nProgram ending")

main()
