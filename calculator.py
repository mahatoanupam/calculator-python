while True:
    print("\n1. Add\n2. Substract\n3.
Multiply\n4. Divide\n5. Exit")
    choice = input("Choose Operation: ")

    if choice == '5' :
        break

    a = float(input("Enter first number:"))
    b = float(input("Enter second number:"))
    if choice == '1':
        print("Result:", a + b)
    elif choice == '2':
        print("Result:" a - b)
    elif choice == '3':
        print("Result:" a * b)
    elif choice == '4':
        print("Result:" a / b)
    else:
        print("Invalid choice")
