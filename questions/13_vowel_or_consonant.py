import sys

def main():
    s = sys.stdin.read().strip()
    if not s:
        return
    ch = s[0].lower()
    if ch in 'aeiou':
        print('vowel')
    elif ch.isalpha():
        print('consonant')
    else:
        print('invalid')

if __name__ == '__main__':
    main()
