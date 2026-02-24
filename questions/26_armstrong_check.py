import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    digits = list(str(n))
    p = len(digits)
    total = sum(int(d) ** p for d in digits)
    print('armstrong' if total == n else 'not armstrong')

if __name__ == '__main__':
    main()
