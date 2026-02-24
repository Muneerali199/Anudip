import sys

def main():
    lines = sys.stdin.read().strip().splitlines()
    if not lines:
        return
    a = lines[0].split() if len(lines) > 0 else []
    b = lines[1].split() if len(lines) > 1 else []
    seen = set()
    out = []
    for x in a + b:
        if x not in seen:
            seen.add(x)
            out.append(x)
    if out:
        print(' '.join(out))

if __name__ == '__main__':
    main()
