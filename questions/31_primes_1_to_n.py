import sys

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    out = [str(i) for i in range(2, n + 1) if is_prime(i)]
    print(' '.join(out))

if __name__ == '__main__':
    main()
