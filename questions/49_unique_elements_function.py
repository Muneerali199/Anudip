import sys

def unique(lst):
    seen = set()
    out = []
    for x in lst:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    print(' '.join(unique(data)))

if __name__ == '__main__':
    main()
