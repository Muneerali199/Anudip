import sys

def main():
    s = sys.stdin.read()
    if not s:
        return
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    for ch in s:
        if freq[ch] == 1:
            print(ch)
            return
    print('none')

if __name__ == '__main__':
    main()
