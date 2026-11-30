# Task 7: Character Analyzer
# Topics: Dictionaries, Loops & Functions
# Write analyze_text(text) to count letters, digits, spaces, and special characters. Return the counts in a dictionary and display the result

def analyze_text(text):
    result = {
        "letters": 0,
        "digits": 0,
        "spaces": 0,
        "special_characters": 0
    }

    for char in text:
        if char.isalpha():
            result["letters"] += 1

        elif char.isdigit():
            result["digits"] += 1

        elif char.isspace():
            result["spaces"] += 1

        else:
            result["special_characters"] += 1

    return result



user_text = input("Enter some text: ")


counts = analyze_text(user_text)


print("\nCharacter Analysis:")
for category, count in counts.items():
    print(f"{category.capitalize()}: {count}")
