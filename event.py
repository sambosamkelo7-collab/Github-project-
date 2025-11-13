def check_event_order():
    while True:
        try:
            number =int(input("Enter your number:"))
            if number % 2 == 0:
                print(f"{number} is an even number.")
            else:
                print(f"{number} is an odd number.")
            break
        except ValueError:
            print("Invalid number,number,enter an integer.")
            check_even_odd()