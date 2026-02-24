import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    total = 0
    i = 2
    while i <= n:
        total += i
        i += 2
    print(total)

if __name__ == '__main__':
    main()
