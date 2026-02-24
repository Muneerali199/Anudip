import sys

def main():
    data = sys.stdin.read().strip().split()
    if len(data) < 3:
        return
    a, b, c = map(float, data[:3])
    if a + b <= c or a + c <= b or b + c <= a:
        print('not_triangle')
    elif a == b == c:
        print('equilateral')
    elif a == b or b == c or a == c:
        print('isosceles')
    else:
        print('scalene')

if __name__ == '__main__':
    main()
