# A Simple Text Analyzer

A Python command-line application that analyzes user-entered text and reports character statistics. It classifies each character as a vowel, consonant, digit, space, or special character.

## Project Overview

The application accepts a line of text, examines each character, and displays a concise analysis summary. It is designed as a beginner-friendly programming project that also demonstrates foundational text-processing and data-classification concepts relevant to data analysis.

## Features

- **Total character count:** Includes every character entered, including spaces and punctuation.
- **Vowel count:** Counts English vowels (`a`, `e`, `i`, `o`, `u`) without case sensitivity.
- **Consonant count:** Counts alphabetic characters other than vowels.
- **Digit count:** Counts numeric digits.
- **Space count:** Counts ordinary space characters.
- **Special character count:** Counts characters that do not fall into the preceding categories, including punctuation and tabs.

## Technology

- **Language:** Python 3
- **Interface:** Command-Line Interface (CLI)
- **Dependencies:** Python standard library only

## Concepts Demonstrated

- Variables and dictionaries
- User input and output
- `for` loops and conditional statements
- String methods: `lower()`, `isalpha()`, and `isdigit()`
- Built-in function: `len()`
- Counters and basic classification logic
- Functions and a main-entry-point guard

## Repository Structure

```text
A-simple-text-analyzer/
├── README.md
├── .gitignore
├── src/
│   └── main.py
├── Documentation/
│   └── Project_Documentation.pdf
└── Presentation/
    └── Text_Analyzer_Presentation.pptx
```

## How to Run

### Prerequisite
Install Python 3 and ensure `python` (or `python3`) is available in your terminal.

### Clone the repository

```bash
git clone https://github.com/SristiDas/A-simple-text-analyzer.git
cd A-simple-text-analyzer
```

### Run the application

```bash
python src/main.py
```

On some systems, use:

```bash
python3 src/main.py
```

## Sample Run

```text
Enter a sentence: Hello World 123!

Text Analysis Summary
---------------------
Total characters: 16
Vowels: 3
Consonants: 7
Digits: 3
Spaces: 2
Special characters: 1
```

## Classification Rules

Each character is assigned to exactly one category, in this order:

1. English vowel
2. Other alphabetic character (consonant)
3. Digit
4. Ordinary space
5. Special character (everything else)

The total character count includes all characters in the input. The categories therefore add up to the total.

## Data Analyst Perspective

This project illustrates a simple data-quality and text-profiling workflow: accept raw text, classify individual values, aggregate category counts, and present a structured summary. The same pattern can be extended to exploratory text analysis and preprocessing tasks.

## Limitations

- The vowel rule is based on the five English vowels.
- Accented letters are treated as alphabetic characters; unless they match one of the five vowels, they are counted as consonants.
- Only the ordinary space character is counted as a space. Tabs and line-break characters are classified as special characters.
- The program analyzes one line of input at a time.

## Future Enhancements

- Word and sentence counts
- Uppercase and lowercase counts
- Most frequently occurring character
- Word-frequency analysis
- Text readability statistics
- File-based text analysis
- Exporting results to CSV for further analysis

## Author

**Sristi Das**
