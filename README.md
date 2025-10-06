

This small repository contains two simple Python scripts for practice:

- `maths.py` — compute the square of an integer (interactive)
- `factorial.py` — compute the factorial of an integer (interactive)

## Requirements

- Python 3.8+ (the workspace is set up with Python 3.13 in the examples below)

## maths.py

Description:

- Reads an integer from standard input and prints its square.
- Accepts integers only; entering non-integer input prints a friendly error message.

Usage (PowerShell):

```powershell
python "c:\Users\laksh\OneDrive\Desktop\folders\practice\New folder\tutedude python\maths.py"
# Then enter an integer when prompted
```

Example interactive session:

```
Enter an integer: 5
square: 25
```

Notes:

- The script prints only the square and does not accept floats. If you need floats, modify the file to use `float()` instead of `int()`.

## factorial.py

Description:

- Recursively computes the factorial of an integer.
- Prints a message if a negative number is provided (factorial undefined for negative numbers).

Usage (PowerShell):

```powershell
python "c:\Users\laksh\OneDrive\Desktop\folders\practice\New folder\tutedude python\factorial.py"
# Then enter an integer when prompted
```

Example interactive session:

```
Enter a number to compute its factorial: 5
the factorial of 5 is: 120
```

Notes and caveats:

- `factorial.py` uses recursion and may hit the recursion limit for large inputs; for very large factorials consider using an iterative approach.
- Neither script performs input bounds checking beyond basic parsing; consider adding validation if you expect huge numbers or non-integer input.

## License

This workspace is for practice and learning; adapt the code as you like.