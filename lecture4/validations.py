score = int(input("Enter score: "))
while score < 0 or score > 100:
    print("error: score cannot be less than negative")
    print("or greater than 100")
    score = int(input("Enter the correct score: "))