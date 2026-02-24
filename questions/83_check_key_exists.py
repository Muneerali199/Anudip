import sys

def parse_dict_line(line):
    d = {}
    for pair in line.split():
        if ':' in pair:
            k, v = pair.split(':', 1)
            d[k] = v
    return d

def main():
    lines = sys.stdin.read().strip().splitlines()
    if len(lines) < 2:
        return
    d = parse_dict_line(lines[0])
    key = lines[1].strip()
    print('yes' if key in d else 'no')

if __name__ == '__main__':
    main()
