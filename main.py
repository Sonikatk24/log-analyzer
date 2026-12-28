"""Summarizes log levels and frequent errors."""
from collections import Counter

def analyze(lines):
    levels = Counter(line.split()[0] for line in lines if line.strip())
    errors = Counter(line.split(" ", 1)[1] for line in lines if line.startswith("ERROR "))
    return levels, errors


if __name__ == "__main__":
    logs = ["INFO server started", "ERROR database timeout", "WARN disk 80% full",
            "ERROR database timeout", "INFO user login", "ERROR file missing"]
    levels, errors = analyze(logs)
    for name, n in levels.most_common():
        print(f"{name:6} {n}")
    print("Top error:", errors.most_common(1)[0][0])
