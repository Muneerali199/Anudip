import sys

def count_vowels(s):
    return sum(1 for ch in s.lower() if ch in 'aeiou')

def main():
    s = sys.stdin.read()
    if not s:
        return
    print(count_vowels(s))

if __name__ == '__main__':
    main()
