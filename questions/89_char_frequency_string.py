import sys

def main():
    s = sys.stdin.read()
    if not s:
        return
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    for k in freq:
        print(k, freq[k])

if __name__ == '__main__':
    main()
