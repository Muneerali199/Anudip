import sys

def main():
    data = sys.stdin.read().strip().split()
    if len(data) < 2:
        return
    a, b = map(float, data[:2])
    print(a if a > b else b)

if __name__ == '__main__':
    main()
