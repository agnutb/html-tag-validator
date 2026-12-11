# HTML File Validator

## Description

This project is a simple HTML file validator developed using Python. It checks HTML documents for basic structural errors and verifies that opening and closing tags are properly matched using a custom stack implementation.

## Project Files

- 'main.py' – Handles command-line input and runs the validator.
- 'validator.py' – Reads the HTML file and performs the validation.
- 'stack.py' – Contains the custom stack implementation used to track HTML tags.
- 'test.html','valid.html', 'invalid.html', 'invalid_missing_doctype.html' - Used for testing.

## Features

- Checks for a valid DOCTYPE declaration.
- Checks the basic HTML document structure.
- Matches opening and closing tags.
- Detects unclosed, unexpected, and mismatched tags.
- Recognizes HTML comments and void elements.
- Handles quoted attributes, including values containing `>` characters.
- Reports errors with their corresponding line numbers.

## Requirements

- Python 3

## How to Run

Run the following command in the terminal:

```bash
python main.py file.html
```

Replace `file.html` with the path to the HTML file you want to check.

## Expected Output

If the document passes the assignment's validation rules:

```text
Valid HTML under the assignment rules
```

Otherwise, the program displays an error message with the relevant line number.
