import sys

def main():
    data = sys.stdin.read().strip().split()
    seen = set()
    out = []
    for x in data:
        if x not in seen:
            seen.add(x)
            out.append(x)
    if out:
        print(' '.join(out))

if __name__ == '__main__':
    main()
