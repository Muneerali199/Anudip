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
    print('prime' if is_prime(n) else 'not prime')

if __name__ == '__main__':
    main()
