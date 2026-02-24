import sys

def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)

def main():
    data = sys.stdin.read().strip().split()
    if len(data) < 2:
        return
    base = float(data[0])
    exp = int(float(data[1]))
    print(power(base, exp))

if __name__ == '__main__':
    main()
