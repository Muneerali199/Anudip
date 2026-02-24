import sys

def main():
    s = sys.stdin.read()
    if not s:
        return
    print(''.join(ch for ch in s if ch != ' '))

if __name__ == '__main__':
    main()
