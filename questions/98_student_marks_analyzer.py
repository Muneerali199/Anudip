import sys

def grade(m):
    if m >= 90:
        return 'A+'
    if m >= 80:
        return 'A'
    if m >= 70:
        return 'B'
    if m >= 60:
        return 'C'
    if m >= 50:
        return 'D'
    return 'F'

def main():
    lines = sys.stdin.read().strip().splitlines()
    marks = {}
    for line in lines:
        parts = line.split()
        if len(parts) >= 2:
            name = parts[0]
            score = float(parts[1])
            if 0 <= score <= 100:
                marks[name] = score
    if not marks:
        return
    avg = sum(marks.values()) / len(marks)
    topper = max(marks, key=marks.get)
    print(f"average:{avg}")
    print(f"topper:{topper}")
    for name in marks:
        print(f"{name}:{grade(marks[name])}")

if __name__ == '__main__':
    main()
