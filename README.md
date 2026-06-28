# Engineering Calculator

A safe command-line engineering calculator written in Python.

The project supports basic and advanced math operations without using unsafe `eval`.
It parses expressions with Python's `ast` module and allows only approved operations,
functions, and constants.

## Features

- Basic operations: `+`, `-`, `*`, `/`, `//`, `%`
- Powers: `2 ** 10`
- Parentheses: `(2 + 3) * 4`
- Math functions:
  - `sqrt(25)`
  - `cbrt(27)`
  - `sin(pi / 2)`
  - `cos(0)`
  - `tan(radians(45))`
  - `log(8, 2)`
  - `log10(1000)`
  - `factorial(5)`
  - `floor(4.9)`
  - `ceil(4.1)`
  - `abs(-10)`
  - `round(3.14159, 2)`
- Constants:
  - `pi`
  - `e`
  - `tau`
- Command history
- Simple CLI commands:
  - `help`
  - `history`
  - `clear`
  - `exit`

## Project structure

```text
engineering_calculator/
├── src/
│   └── engineering_calculator/
│       ├── __init__.py
│       ├── calculator.py
│       └── cli.py
├── tests/
│   └── test_calculator.py
├── main.py
├── pyproject.toml
├── .gitignore
└── README.md
```

## How to run

From the project folder:

```bash
python main.py
```

Or:

```bash
python -m engineering_calculator.cli
```

If you use the second command without installing the package, run it like this:

```bash
PYTHONPATH=src python -m engineering_calculator.cli
```

On Windows PowerShell:

```powershell
$env:PYTHONPATH="src"
python -m engineering_calculator.cli
```

## Examples

```text
> 2 + 2 * 5
12
```

```text
> sqrt(81)
9
```

```text
> 2 ** 10
1024
```

```text
> sin(pi / 2)
1
```

```text
> log(8, 2)
3
```

```text
> factorial(5)
120
```

```text
> history
1. 2 + 2 * 5 = 12
2. sqrt(81) = 9
```

## Run tests

Install pytest:

```bash
pip install pytest
```

Run:

```bash
pytest
```

## Why not eval?

`eval()` can execute dangerous code if user input is not controlled.

This calculator uses `ast` and evaluates only safe mathematical expressions.
For example, file operations, imports, attributes, lists, dictionaries, and unknown names are blocked.

## GitHub upload

```bash
git init
git add .
git commit -m "Initial engineering calculator"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/engineering-calculator.git
git push -u origin main
```
