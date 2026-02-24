import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    print('yes' if n % 3 == 0 and n % 5 == 0 else 'no')

if __name__ == '__main__':
    main()
