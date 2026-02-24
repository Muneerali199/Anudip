import sys

def main():
    data = sys.stdin.read().strip().split()
    if len(data) < 3:
        return
    a, b, c = map(float, data[:3])
    print(max(a, b, c))

if __name__ == '__main__':
    main()
