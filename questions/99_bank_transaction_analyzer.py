import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    opening = float(data[0])
    tx = list(map(float, data[1:]))
    balance = opening + sum(tx)
    withdrawals = [t for t in tx if t < 0]
    deposits = [t for t in tx if t > 0]
    largest_withdrawal = min(withdrawals) if withdrawals else 0.0
    deposit_count = len(deposits)
    print(f"balance:{balance}")
    print(f"largest_withdrawal:{largest_withdrawal}")
    print(f"deposit_count:{deposit_count}")

if __name__ == '__main__':
    main()
