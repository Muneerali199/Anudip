import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    t = tuple(data)
    print('unique' if len(set(t)) == len(t) else 'not unique')

if __name__ == '__main__':
    main()
