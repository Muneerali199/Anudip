import sys

def main():
    s = sys.stdin.read()
    if not s:
        return
    count = sum(1 for ch in s.lower() if ch in 'aeiou')
    print(count)

if __name__ == '__main__':
    main()
