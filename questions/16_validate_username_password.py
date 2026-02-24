import sys

def main():
    data = sys.stdin.read().strip().split()
    if len(data) < 4:
        return
    u, p, valid_u, valid_p = data[:4]
    print('valid' if (u == valid_u and p == valid_p) else 'invalid')

if __name__ == '__main__':
    main()
