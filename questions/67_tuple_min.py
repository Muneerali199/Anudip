import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    nums = tuple(map(float, data))
    print(min(nums))

if __name__ == '__main__':
    main()
