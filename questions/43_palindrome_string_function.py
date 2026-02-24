import sys

def is_palindrome(s):
    return s == s[::-1]

def main():
    s = sys.stdin.read().rstrip('
')
    if not s:
        return
    print('palindrome' if is_palindrome(s) else 'not palindrome')

if __name__ == '__main__':
    main()
