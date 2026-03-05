# Virtual Column Creator

A Python library for creating virtual columns in pandas DataFrames based on mathematical expressions.

## Features

- Create virtual columns using mathematical expressions (+, -, *)
- Validates column names (only letters and underscores allowed)
- Validates expressions (only valid characters and operators)
- Handles extra spaces in expressions
- Returns an empty DataFrame if validation fails

## Installation

1. Clone the repository:
```bash
git clone https://github.com/AdrianBobowski/Solution.git
cd solution
```

2. Create a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
source .venv/bin/activate  # On macOS/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Testing

Run the test suite:

```bash
python "test_virtual_column 1.py"
```

Expected output:
```
✓ test_sum_of_two_columns
✓ test_multiplication_of_two_columns
✓ test_subtraction_of_two_columns
✓ test_empty_result_when_invalid_labels
✓ test_empty_result_when_invalid_rules
✓ test_when_extra_spaces_in_rules

6 passed, 0 failed
```

## Validation Rules

- **Column names**: Must contain only letters and underscores (a-z, A-Z, _)
- **Expressions**: Must contain only valid characters: letters, underscores, operators (+, -, *), and spaces
- **Referenced columns**: All columns in the expression must exist in the DataFrame
- **Invalid input**: Returns empty DataFrame if any validation fails

