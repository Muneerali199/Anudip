import sys

def main():
    lines = sys.stdin.read().strip().splitlines()
    if len(lines) < 2:
        return
    lst = lines[0].split()
    k = int(lines[1].strip()) if lines[1].strip() else 0
    if not lst:
        return
    k = k % len(lst)
    rotated = lst[-k:] + lst[:-k]
    print(' '.join(rotated))

if __name__ == '__main__':
    main()
