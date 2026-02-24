import sys

def main():
    data = sys.stdin.read().strip().split()
    if len(data) < 3:
        return
    p, r, t = map(float, data[:3])
    print((p * r * t) / 100)

if __name__ == '__main__':
    main()
