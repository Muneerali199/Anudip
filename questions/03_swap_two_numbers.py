import sys

def main():
    data = sys.stdin.read().strip().split()
    if len(data) < 2:
        return
    a, b = data[0], data[1]
    print(b, a)

if __name__ == '__main__':
    main()
