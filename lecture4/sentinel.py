keep_going = "y"
while keep_going == "y":
    sales = float(input("Enter sales: "))
    comm_rate = float(input("Enter commission rate: "))
    commission = sales * comm_rate
    print(f"The commission is ${commission:.2f}")
    keep_going = input("Do you want to continue? (y/n): ")