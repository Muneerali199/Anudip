import sys

def main():
    s = sys.stdin.read().rstrip('
')
    if not s:
        return
    out = []
    for i in range(len(s) - 1, -1, -1):
        out.append(s[i])
    print(''.join(out))

if __name__ == '__main__':
    main()
