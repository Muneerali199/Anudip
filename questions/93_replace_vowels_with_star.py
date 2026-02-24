import sys

def main():
    s = sys.stdin.read()
    if not s:
        return
    out = []
    for ch in s:
        if ch.lower() in 'aeiou':
            out.append('*')
        else:
            out.append(ch)
    print(''.join(out), end='')

if __name__ == '__main__':
    main()
