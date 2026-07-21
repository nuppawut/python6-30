str_input = input("Enter a string: ")
vowels = "AEIOU"
modified_str = ""
for data in str_input:
    upper_data = data.upper()
    if upper_data in vowels:
        modified_str += "*"
    else:
        modified_str += upper_data
print("Modified string:", modified_str)