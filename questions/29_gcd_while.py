import sys

def main():
    data = sys.stdin.read().strip().split()
    if len(data) < 2:
        return
    a, b = map(int, data[:2])
    while b != 0:
        a, b = b, a % b
    print(abs(a))

if __name__ == '__main__':
    main()
