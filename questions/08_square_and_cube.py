import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = float(s)
    print(n * n, n * n * n)

if __name__ == '__main__':
    main()
