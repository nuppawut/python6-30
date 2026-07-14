hours = int(input("Enter the number of hours worked: "))
pay_rate = float(input("Enter the hourly pay rate: "))

gross_pay = (hours * pay_rate)
if hours > 40:
    gross_pay = (40 * pay_rate) + ((hours - 40) * pay_rate * 1.5)
print("Gross pay: $", f"{gross_pay:.2f}")