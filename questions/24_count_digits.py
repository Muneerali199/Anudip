import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    if n == 0:
        print(1)
        return
    n = abs(n)
    count = 0
    while n > 0:
        count += 1
        n //= 10
    print(count)

if __name__ == '__main__':
    main()
