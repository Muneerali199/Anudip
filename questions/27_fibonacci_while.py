import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    a, b = 0, 1
    out = []
    i = 0
    while i < n:
        out.append(str(a))
        a, b = b, a + b
        i += 1
    print(' '.join(out))

if __name__ == '__main__':
    main()
