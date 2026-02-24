import sys

def grade(marks):
    if marks >= 90:
        return 'A+'
    if marks >= 80:
        return 'A'
    if marks >= 70:
        return 'B'
    if marks >= 60:
        return 'C'
    if marks >= 50:
        return 'D'
    return 'F'

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    marks = float(s)
    print(grade(marks))

if __name__ == '__main__':
    main()
