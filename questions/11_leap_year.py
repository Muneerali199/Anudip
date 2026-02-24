import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    y = int(s)
    is_leap = (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)
    print('leap' if is_leap else 'not leap')

if __name__ == '__main__':
    main()
