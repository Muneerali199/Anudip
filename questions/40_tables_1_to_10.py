import sys

def main():
    for i in range(1, 11):
        row = [str(i * j) for j in range(1, 11)]
        print(' '.join(row))

if __name__ == '__main__':
    main()
