while True:
    n = int(input("Enter a number: "))
    fact = 1

    for i in range(1, n + 1):
        fact = fact * i

    print("Factorial is:", fact)

    while True:
        choice = input("Press 1 to continue or 0 to exit: ")
        if choice == "1":
            break
        elif choice == "0":
            exit()
        else:
            print("Invalid input, try again.")
