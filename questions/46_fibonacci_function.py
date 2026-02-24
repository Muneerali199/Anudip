import sys

def fib(n):
    a, b = 0, 1
    out = []
    for _ in range(n):
        out.append(str(a))
        a, b = b, a + b
    return out

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    print(' '.join(fib(n)))

if __name__ == '__main__':
    main()
