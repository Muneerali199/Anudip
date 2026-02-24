import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    nums = list(map(int, data))
    evens = [str(x) for x in nums if x % 2 == 0]
    odds = [str(x) for x in nums if x % 2 != 0]
    print(' '.join(evens))
    print(' '.join(odds))

if __name__ == '__main__':
    main()
