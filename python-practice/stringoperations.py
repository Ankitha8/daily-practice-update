def reverse_string(text):
    return text[::-1]  # Slicing reverses the string in one step


def count_vowels(text):
    return sum(
        1 for char in text if char in "aeiouAEIOU"
    )  # Counts matching vowels


def to_uppercase(text):
    return text.upper() 