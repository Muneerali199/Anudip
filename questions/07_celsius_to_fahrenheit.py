import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    c = float(s)
    print((c * 9 / 5) + 32)

if __name__ == '__main__':
    main()
