import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    t = tuple(data)
    print(list(t))

if __name__ == '__main__':
    main()
