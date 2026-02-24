import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    print('palindrome' if data == data[::-1] else 'not palindrome')

if __name__ == '__main__':
    main()
