import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    freq = {}
    for x in data:
        freq[x] = freq.get(x, 0) + 1
    for k in freq:
        print(k, freq[k])

if __name__ == '__main__':
    main()
