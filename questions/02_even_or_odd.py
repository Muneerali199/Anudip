import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    print('even' if n % 2 == 0 else 'odd')

if __name__ == '__main__':
    main()
