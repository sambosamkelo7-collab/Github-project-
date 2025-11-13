try:# try the block of code below
    num=int(input("Enter a number: "))# accepts int as input
    print("The square is:",num**2)# take the user input to the expone
except ValueError:# exeption and error handling
    print("Please enter a valid integer.")