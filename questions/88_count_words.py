import sys

def main():
    s = sys.stdin.read()
    if not s:
        return
    print(len(s.split()))

if __name__ == '__main__':
    main()
