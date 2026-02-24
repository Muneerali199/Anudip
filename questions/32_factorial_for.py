import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    res = 1
    for i in range(1, n + 1):
        res *= i
    print(res)

if __name__ == '__main__':
    main()
