import sys

def parse_dict_line(line):
    d = {}
    for pair in line.split():
        if ':' in pair:
            k, v = pair.split(':', 1)
            d[k] = float(v)
    return d

def main():
    line = sys.stdin.read().strip()
    if not line:
        return
    d = parse_dict_line(line)
    if d:
        print(max(d, key=d.get))

if __name__ == '__main__':
    main()
