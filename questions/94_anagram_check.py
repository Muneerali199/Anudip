import sys

def main():
    lines = sys.stdin.read().strip().splitlines()
    if len(lines) < 2:
        return
    a = lines[0].replace(' ', '').lower()
    b = lines[1].replace(' ', '').lower()
    print('anagram' if sorted(a) == sorted(b) else 'not anagram')

if __name__ == '__main__':
    main()
