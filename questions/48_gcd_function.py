import sys

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)

def main():
    data = sys.stdin.read().strip().split()
    if len(data) < 2:
        return
    a, b = map(int, data[:2])
    print(gcd(a, b))

if __name__ == '__main__':
    main()
