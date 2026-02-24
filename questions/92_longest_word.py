import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    words = s.split()
    longest = max(words, key=len) if words else ''
    print(longest)

if __name__ == '__main__':
    main()
