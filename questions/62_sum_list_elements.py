import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    nums = list(map(float, data))
    total = sum(nums)
    if total.is_integer():
        print(int(total))
    else:
        print(total)

if __name__ == '__main__':
    main()
