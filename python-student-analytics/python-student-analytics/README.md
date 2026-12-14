# Student Performance Analytics (Python)

Reads student marks from a CSV file and prints a full analytics report:
per-student totals and grades, subject statistics, grade distribution,
top performers and pass rate. Uses only the Python standard library.

## Requirements
- Python 3.9 or newer

## Run in VS Code
1. Open the `python-student-analytics` folder in VS Code.
2. Select the Python interpreter (Ctrl+Shift+P -> "Python: Select Interpreter").
3. Open `main.py` and click the Run button, or run in the terminal:

```
python main.py
```

## Run the tests
```
python -m unittest -v
```

## Project structure
- `analytics.py`        - core logic (grading, statistics, CSV loading)
- `main.py`             - command-line report
- `test_analytics.py`   - unit tests
- `data/students.csv`   - sample data (replace with your own)
