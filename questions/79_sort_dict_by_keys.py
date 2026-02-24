import sys

def parse_dict_line(line):
    d = {}
    for pair in line.split():
        if ':' in pair:
            k, v = pair.split(':', 1)
            d[k] = v
    return d

def main():
    line = sys.stdin.read().strip()
    if not line:
        return
    d = parse_dict_line(line)
    for k in sorted(d.keys()):
        print(f"{k}:{d[k]}")

if __name__ == '__main__':
    main()
