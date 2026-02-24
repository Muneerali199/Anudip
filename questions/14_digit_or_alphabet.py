import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    ch = s[0]
    if ch.isdigit():
        print('digit')
    elif ch.isalpha():
        print('alphabet')
    else:
        print('other')

if __name__ == '__main__':
    main()
