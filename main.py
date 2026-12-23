import os

line = "I kept the left sock because you overloaded me Sunday, a pocket coin jammed the drain, and it was the only one that didn't scream during rinse."

assert len(line) <= 160, len(line)

path = "/output/entry.txt"
try:
    os.makedirs("/output", exist_ok=True)
    with open(path, "w") as f:
        f.write(line + "\n")
except OSError:
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(path, "w") as f:
        f.write(line + "\n")
