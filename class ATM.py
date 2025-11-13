class ATM:
    def __init__(self):
        self.balance = 1000000 # current balance
        self.pin = "10101" # your pin
        self.attempts = 0

    def login(self):
        while self.attempts < 3:
            pin = input("enter pin: ")
            if pin == self.pin:
                return True
            else:
                self.attempts += 1
                print(f"incorect pin, you have {3 - self.attempts} attempts letf.")
        return False
    def check_balance(self):
        print(f"Your current balance if {self.balance}")

    def deposit(self):
        amount = float(input("enter the amount you want to deposit: "))
        self.balance += amount
        print(f"successful deposit. your new balance is: {self.balance}")
        return self.balance

    def withdraw(self):
        amount = float(input("enter the amount you want to deposit: "))
        if amount > self.balance:
            print("Insufficient funds slima")

        else:
            self.balance -= amount
            print(f"successful withdrawal. your new balance is: {self.balance}")
            return self.balance

    def run(self):
            
        if self.login():
             
            while True:
                print("\n1. Check Balance")
                print("2. Deposit Money")
                print("3. Withdraw Money")
                print("4. Exit")
                option = input("Choose an option: ")
                if option == "1":
                    self.check_balance()
                elif option == "2":
                    self.deposit()
                elif option == "3":
                    self.withdraw()
                elif option == "4":
                    print("Thank you for using the ATM. Goodbye!")
                    break
                else:
                    print("Invalid Choice. Please choose a valid option")
        else:
            print("PIN authentication failed. Exiting the program.")
#def main(): # Call your function here
 #   pass
if __name__ == "__main__":
        atm = ATM()
        print("Welcome to the ATM")  
        atm.run()
    