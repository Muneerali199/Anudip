import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    res = 1
    i = 1
    while i <= n:
        res *= i
        i += 1
    print(res)

if __name__ == '__main__':
    main()
