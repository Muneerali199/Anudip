import sys

def main():
    s = sys.stdin.read()
    if not s:
        return
    upper = sum(1 for ch in s if ch.isupper())
    lower = sum(1 for ch in s if ch.islower())
    print(upper, lower)

if __name__ == '__main__':
    main()
