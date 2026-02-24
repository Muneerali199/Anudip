import sys

def main():
    s = sys.stdin.read().rstrip('
')
    if not s:
        return
    print('palindrome' if s == s[::-1] else 'not palindrome')

if __name__ == '__main__':
    main()
