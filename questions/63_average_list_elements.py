import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    nums = list(map(float, data))
    print(sum(nums) / len(nums))

if __name__ == '__main__':
    main()
