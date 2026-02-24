import sys

def main():
    lines = sys.stdin.read().strip().splitlines()
    if len(lines) < 2:
        return
    keys = lines[0].split()
    values = lines[1].split()
    d = {k: v for k, v in zip(keys, values)}
    for k in d:
        print(f"{k}:{d[k]}")

if __name__ == '__main__':
    main()
