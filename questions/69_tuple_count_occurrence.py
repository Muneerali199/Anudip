import sys

def main():
    lines = sys.stdin.read().strip().splitlines()
    if len(lines) < 2:
        return
    t = tuple(lines[0].split())
    x = lines[1].strip()
    print(t.count(x))

if __name__ == '__main__':
    main()
