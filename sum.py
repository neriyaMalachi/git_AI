def sum_numbers(a, b):
    return a + b


def menu():
    # Loops until the user chooses to exit
    while True:
        print("\nMenu:")
        print("1. Sum two numbers")
        print("2. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print(f"Result: {sum_numbers(a, b)}")
        elif choice == "2":
            break
        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    menu()
