def list_to_dict(keys_list, values_list):
    min_length = min(len(keys_list), len(values_list))
    return dict(zip(keys_list, values_list)) if keys_list and values_list else {}

test_cases = [
    (['1', '2', '3'], [1, 2, 3]),
    (['1', '2', '3'], [1, 2]),
    (['1', '2'], [1, 2, 3, 4]),
    ([], [1, 2, 3]),
    (['1', '2', '3'], []),
    ([], []),
    (['a', 'b'], ['abcd', 'efgh'])
]

for keys, values in test_cases:
    result = list_to_dict(keys, values)
    print(f"keys: {keys}")
    print(f"values: {values}")
    print(f"result: {result}")
    print(f"-" * 30)
    