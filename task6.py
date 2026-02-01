def get_middle_chars(s):
    length = len(s)
    mid_index = length // 2
    if length % 2 == 0:
        return s[mid_index - 1 : mid_index + 1]
    else:
        return s[mid_index]
print(f"'hello' -> {get_middle_chars('hello')}")
print(f"'python' -> {get_middle_chars('python')}")
print(f"'A' -> {get_middle_chars('A')}")
print(f"'AB' -> {get_middle_chars('AB')}")