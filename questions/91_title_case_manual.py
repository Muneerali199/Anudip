import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    words = s.split()
    out = []
    for w in words:
        out.append(w[:1].upper() + w[1:].lower())
    print(' '.join(out))

if __name__ == '__main__':
    main()
