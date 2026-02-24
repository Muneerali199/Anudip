import sys

def main():
    data = sys.stdin.read().strip().split()
    if len(data) < 2:
        return
    w, h = map(float, data[:2])
    bmi = w / (h ** 2)
    if bmi < 18.5:
        print('underweight')
    elif bmi < 25:
        print('normal')
    elif bmi < 30:
        print('overweight')
    else:
        print('obese')

if __name__ == '__main__':
    main()
