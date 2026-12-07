"""
Write a function, which takes a non-negative integer (seconds) as input and returns the time in a human-readable format (HH:MM:SS)

HH = hours, padded to 2 digits, range: 00 - 99
MM = minutes, padded to 2 digits, range: 00 - 59
SS = seconds, padded to 2 digits, range: 00 - 59
The maximum time never exceeds 359999 (99:59:59)

You can find some examples in the test fixtures.
"""

def make_readable(seconds):
    hours = seconds // 3600
    remaining = seconds % 3600
    minute = remaining // 60
    sec = remaining % 60
    return f"{hours:02d}:{minute:02d}:{sec:02d}"

print(make_readable(609))

