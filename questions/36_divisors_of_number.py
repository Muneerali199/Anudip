import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    out = [str(i) for i in range(1, n + 1) if n % i == 0]
    print(' '.join(out))

if __name__ == '__main__':
    main()
