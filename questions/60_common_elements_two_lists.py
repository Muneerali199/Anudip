import sys

def main():
    lines = sys.stdin.read().strip().splitlines()
    if not lines:
        return
    a = set(lines[0].split()) if len(lines) > 0 else set()
    b = set(lines[1].split()) if len(lines) > 1 else set()
    common = sorted(a & b)
    if common:
        print(' '.join(common))

if __name__ == '__main__':
    main()
