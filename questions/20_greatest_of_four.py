import sys

def main():
    data = sys.stdin.read().strip().split()
    if len(data) < 4:
        return
    a, b, c, d = map(float, data[:4])
    print(max(a, b, c, d))

if __name__ == '__main__':
    main()
