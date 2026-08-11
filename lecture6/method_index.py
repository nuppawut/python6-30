animals = ["cat", "dog", "rabbit", "hamster", "parrot", "rabbit"]
first_rabbit_index = animals.index("rabbit")
print(f"The index of 'rabbit' is: {first_rabbit_index}")

second_rabbit_index = animals.index("rabbit", first_rabbit_index + 1)
print(f"The index of the second 'rabbit' is: {second_rabbit_index}")