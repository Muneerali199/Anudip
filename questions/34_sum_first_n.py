import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    print(n * (n + 1) // 2)

if __name__ == '__main__':
    main()
