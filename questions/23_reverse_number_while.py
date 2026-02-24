import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    rev = 0
    while n > 0:
        rev = rev * 10 + (n % 10)
        n //= 10
    print(rev)

if __name__ == '__main__':
    main()
