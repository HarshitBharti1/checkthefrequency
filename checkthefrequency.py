test_dict = {'a': 1, 'b': 2, 'c': 1, 'd': 3, 'e': 2}

value_to_check = 2

count = list(test_dict.values()).count(value_to_check)

print(f"The value {value_to_check} appears {count} times in the dictionary.")
