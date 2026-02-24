import sys

def main():
    lines = sys.stdin.read().strip().splitlines()
    if not lines:
        return
    marks = {}
    for line in lines:
        parts = line.split()
        if len(parts) >= 2:
            name = parts[0]
            score = float(parts[1])
            marks[name] = score
    if marks:
        topper = max(marks, key=marks.get)
        print(topper)

if __name__ == '__main__':
    main()
