import sys, math

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    r = float(s)
    print(math.pi * r * r)

if __name__ == '__main__':
    main()
