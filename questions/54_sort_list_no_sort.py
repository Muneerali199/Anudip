import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    nums = list(map(float, data))
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[j] < nums[i]:
                nums[i], nums[j] = nums[j], nums[i]
    print(' '.join(str(x) for x in nums))

if __name__ == '__main__':
    main()
