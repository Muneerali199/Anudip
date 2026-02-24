import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    nums = sorted(set(map(float, data)))
    if len(nums) < 2:
        print('none')
    else:
        print(nums[-2])

if __name__ == '__main__':
    main()
