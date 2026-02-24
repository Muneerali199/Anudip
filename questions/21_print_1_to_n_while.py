import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    i = 1
    out = []
    while i <= n:
        out.append(str(i))
        i += 1
    print(' '.join(out))

if __name__ == '__main__':
    main()
