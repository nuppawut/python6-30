from modulefinder import test

test1 = int(input("Enter the score for test 1: "))
test2 = int(input("Enter the score for test 2: "))
test3 = int(input("Enter the score for test 3: "))
average = (test1 + test2 + test3) / 3
print(f"The average score is: {average:.2f}")

if average >= 90:
    print("Congratulations!")