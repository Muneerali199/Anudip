import sys

def main():
    lines = sys.stdin.read().strip().splitlines()
    if len(lines) < 2:
        return
    a = set(lines[0].split())
    b = set(lines[1].split())
    print('yes' if a.issubset(b) else 'no')

if __name__ == '__main__':
    main()
