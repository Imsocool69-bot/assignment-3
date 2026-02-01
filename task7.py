def create_acronym(phrase):
    words = phrase.split()
    acronym = ""
    for word in words:
        acronym += word[0].upper()
    return acronym
input_phrase = "unidentified foreign object"
output_acronym = create_acronym(input_phrase)
print(f"Input: \"{input_phrase}\"")
print(f"Output: \"{output_acronym}\"")
print(f"Input: \"national aeronautics and space administration\"")
print(f"Output: \"{create_acronym('national aeronautics and space administration')}\"")