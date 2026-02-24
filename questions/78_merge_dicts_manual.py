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
    a = parse_dict_line(lines[0])
    b = parse_dict_line(lines[1])
    out = {}
    for k, v in a.items():
        out[k] = v
    for k, v in b.items():
        out[k] = v
    for k in out:
        print(f"{k}:{out[k]}")

if __name__ == '__main__':
    main()
