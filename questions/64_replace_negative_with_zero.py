import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    nums = list(map(float, data))
    out = [str(x if x >= 0 else 0) for x in nums]
    print(' '.join(out))

if __name__ == '__main__':
    main()
