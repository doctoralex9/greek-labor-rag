from chunking import fixed_size_chunks

assert fixed_size_chunks("abcdefghij", 4, 1) == ["abcd", "defg", "ghij"]
assert fixed_size_chunks("abcdefghij", 5, 0) == ["abcde", "fghij"]
assert fixed_size_chunks("abcdefghij", 3, 1) == ["abc", "cde", "efg", "ghi", "ij"]
assert fixed_size_chunks("abcdefghij", 5, 3) == ["abcde", "cdefg", "efghi", "ghij"]
print("all tests passed")