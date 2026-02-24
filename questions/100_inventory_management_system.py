import sys

def parse_stock_line(line):
    stock = {}
    for pair in line.split():
        if ':' in pair:
            k, v = pair.split(':', 1)
            stock[k] = int(v)
    return stock

def main():
    lines = sys.stdin.read().strip().splitlines()
    if len(lines) < 2:
        return
    stock = parse_stock_line(lines[0])
    updates = parse_stock_line(lines[1])
    restock_level = int(lines[2].strip()) if len(lines) > 2 and lines[2].strip() else 5
    restock_amount = int(lines[3].strip()) if len(lines) > 3 and lines[3].strip() else 10
    for item, delta in updates.items():
        stock[item] = stock.get(item, 0) + delta
    restocked = []
    for item in list(stock.keys()):
        if stock[item] < restock_level:
            stock[item] += restock_amount
            restocked.append(item)
    total = sum(stock.values())
    for item in stock:
        print(f"{item}:{stock[item]}")
    if restocked:
        print('restocked:' + ' '.join(restocked))
    print(f"total:{total}")

if __name__ == '__main__':
    main()
