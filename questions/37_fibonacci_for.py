import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    a, b = 0, 1
    out = []
    for _ in range(n):
        out.append(str(a))
        a, b = b, a + b
    print(' '.join(out))

if __name__ == '__main__':
    main()
