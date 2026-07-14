num_employees = int(input("Enter the number of employees: "))

if num_employees < 50:
    print("This is a Small company")
elif num_employees < 250:
    print("This is a Medium company")
elif num_employees >= 250:
    print("This is a Large company")