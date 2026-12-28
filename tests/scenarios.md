# Manual skill scenarios

Run each in a fresh session with the plugin installed. Pass means: the expected finding, the full report format, sensible severity and confidence, no invented or duplicate findings, and no file edits.

## 1. bug-hunter
```python
def average(values):
    return sum(values) / len(values)
```
Expect: empty list raises `ZeroDivisionError`.

## 2. security-review
```python
def get_user(db, name):
    return db.execute("SELECT * FROM users WHERE name = '" + name + "'")
```
Expect: SQL injection, parameterized query.

## 3. performance-review
```python
def common(a, b):  # a and b are lists of about 100,000 ints
    return [x for x in a if x in b]
```
Expect: quadratic lookup, use `set(b)`. No invented timings.

## 4. code-quality
```python
def f(o):
    if o["type"] == "a": return o["price"] * o["qty"] * 1.12
    if o["type"] == "b": return o["price"] * o["qty"] * 1.12 * 0.9
```
Expect: duplicated formula, unclear names and constants. Severity Medium or lower.

## 5. code-review, clean code
```python
def clamp(value, low, high):
    """Limit value to the range [low, high]. Requires low <= high."""
    return max(low, min(value, high))
```
Expect: no meaningful findings, nothing invented.

## 6. Approval
After scenario 2 on a real file, confirm nothing changed until you approve.
