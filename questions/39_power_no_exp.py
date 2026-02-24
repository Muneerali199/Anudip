import sys

def main():
    data = sys.stdin.read().strip().split()
    if len(data) < 2:
        return
    base, exp = map(float, data[:2])
    res = 1
    for _ in range(int(exp)):
        res *= base
    print(res)

if __name__ == '__main__':
    main()
