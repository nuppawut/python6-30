kg = "y"
while kg == "y":
    wholesale = float(input("Enter wholesale cost: "))
    retail_price = wholesale * 2.5
    print(f"The retail price is ${retail_price:.2f}")
    kg = input("Do you want to continue? (y/n): ")