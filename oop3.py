class Employee:

    def accept(self):
        self.emp = int(input("Enter Employee ID: "))
        self.name = input("Enter Employee Name: ")
        self.salary = float(input("Enter Salary: "))

    def calculate(self):
        self.hra = self.salary * 9 / 100
        self.ta = self.salary * 8 / 100
        self.ma = self.salary * 7 / 100
        self.final_salary = self.salary + self.hra + self.ta + self.ma

    def display(self):
        print("\n----- SALARY SLIP -----")
        print("Employee ID :", self.emp)
        print("Employee Name :", self.name)
        print("Salary :", self.salary)
        print("HRA :", self.hra)
        print("TA :", self.ta)
        print("MA :", self.ma)
        print("Final Salary :", self.final_salary)


emp_dict = {}

e = Employee()
e.accept()
e.calculate()

emp_dict[e.emp] = e

e.display()



pin = "1234"
balance = 1000
attempts = 0

while attempts < 3:
    p = input("Enter PIN: ")
    if p == pin:
        break
    attempts += 1
    print("Wrong PIN!")

if attempts == 3:
    print("Account locked!")
else:
    while True:
        print("\n1. Balance Enquiry")
        print("2. Deposit")
        print("3. Withdrawal")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            print("Balance:", balance)

        elif choice == "2":
            amount = float(input("Enter deposit amount: "))
            balance += amount
            print("Deposit successful")
            continue

        elif choice == "3":
            amount = float(input("Enter withdrawal amount: "))
            if amount > balance:
                print("Insufficient balance")
                continue
            balance -= amount
            print("Withdrawal successful")

        elif choice == "4":
            print("Thank you for using ATM!")
            break

        else:
            print("Invalid choice!")
            continue