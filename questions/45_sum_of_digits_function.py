import sys

def sum_digits(n):
    return sum(int(d) for d in str(abs(n)))

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    n = int(s)
    print(sum_digits(n))

if __name__ == '__main__':
    main()
