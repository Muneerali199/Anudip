import sys

def main():
    data = sys.stdin.read().strip().split()
    total = 0
    for tok in data:
        n = float(tok)
        if n == 0:
            break
        total += n
    if data:
        if total.is_integer():
            print(int(total))
        else:
            print(total)

if __name__ == '__main__':
    main()
