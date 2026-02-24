import sys

def main():
    s = sys.stdin.read()
    if not s:
        return
    seen = set()
    out = []
    for ch in s:
        if ch not in seen:
            seen.add(ch)
            out.append(ch)
    print(''.join(out), end='')

if __name__ == '__main__':
    main()
