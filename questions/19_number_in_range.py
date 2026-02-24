import sys

def main():
    data = sys.stdin.read().strip().split()
    if len(data) < 3:
        return
    n, low, high = map(float, data[:3])
    print('yes' if low <= n <= high else 'no')

if __name__ == '__main__':
    main()
