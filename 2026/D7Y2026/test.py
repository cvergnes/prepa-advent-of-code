import re

text = "A is at 10606,13707"
pattern = r"(\w+) is at (\d+),(\d+)"

match = re.search(pattern, text)
if match:
    print(match.groups())  # ('A', '10606', '13707')