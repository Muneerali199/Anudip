import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = float(s)
    if n > 0:
        print('positive')
    elif n < 0:
        print('negative')
    else:
        print('zero')

if __name__ == '__main__':
    main()
