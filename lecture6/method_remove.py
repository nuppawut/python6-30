fruits_with_duplicates = ["apple", "banana", "apple", "cherry", "banana", "apple", "kiwi"]

while "apple" in fruits_with_duplicates:
    fruits_with_duplicates.remove("apple")
while "banana" in fruits_with_duplicates:
    fruits_with_duplicates.remove("banana")
print(f"Fruits list after removing : {fruits_with_duplicates}")