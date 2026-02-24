import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    out = []
    for i in range(len(data) - 1, -1, -1):
        out.append(data[i])
    print(' '.join(out))

if __name__ == '__main__':
    main()
