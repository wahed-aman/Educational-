a = int(input("Enter a number : "))
b = int(input("Enter a number : "))
total = 0 


menu = """
  1. Abstraction
  2. Subtraction
  3. Multiplication
  4. Division
  5. Square
  6. Modulus
  7. Exit

"""
while True:
    print(menu)
    choice = int(input("Enter your choice (1/2/3/4/5/6/7) : "))


    if choice == 1 :
        total = a + b
        print("Abstraction:", total)

    elif choice == 2 :
        total = a - b
        print("Subtraction:", total)

    elif choice == 3 :
        total = a * b
        print("Multiplication:", total)

    elif choice == 4 :
        total = a / b
        print("Division:", total)

    elif choice == 5 :
        total = a ** 2
        print("Square:", total)

    elif choice == 6 :
        total = a % b
        print("Modulus:", total)

    elif choice == 7 :
        print("Exiting...")
        break

    else:
        print("Invalid choice. Please try again.")
