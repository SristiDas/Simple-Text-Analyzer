"""A Simple Text Analyzer
A command-line application that classifies characters in user-provided text.
"""

def analyze_text(text):
    """Return character statistics for the supplied text."""
    result = {
        "total_characters": len(text),
        "vowels": 0,
        "consonants": 0,
        "digits": 0,
        "spaces": 0,
        "special_characters": 0,
    }

    for character in text:
        if character.lower() in "aeiou" and character.isalpha():
            result["vowels"] += 1
        elif character.isalpha():
            result["consonants"] += 1
        elif character.isdigit():
            result["digits"] += 1
        elif character == " ":
            result["spaces"] += 1
        else:
            result["special_characters"] += 1

    return result


def main():
    """Collect input, run the analysis, and display the summary."""
    text = input("Enter a sentence: ")
    analysis = analyze_text(text)

    print("\nText Analysis Summary")
    print("---------------------")
    print("Total characters:", analysis["total_characters"])
    print("Vowels:", analysis["vowels"])
    print("Consonants:", analysis["consonants"])
    print("Digits:", analysis["digits"])
    print("Spaces:", analysis["spaces"])
    print("Special characters:", analysis["special_characters"])


if __name__ == "__main__":
    main()
