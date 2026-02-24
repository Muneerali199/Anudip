from datetime import datetime


class Transaction:
    def __init__(self, transaction_id, date, transaction_type, amount, description):
        self.transaction_id = transaction_id
        self.date = date
        self.transaction_type = transaction_type
        self.amount = amount
        self.description = description


class BankTransactionAnalyzer:
    def __init__(self):
        self.transactions = []
        self.balance = 0

    def add_transaction(self, transaction_type, amount, description=""):
        tid = len(self.transactions) + 1
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        transaction = Transaction(tid, date, transaction_type, amount, description)
        self.transactions.append(transaction)
        
        if transaction_type.lower() == 'deposit':
            self.balance += amount
        elif transaction_type.lower() == 'withdrawal':
            self.balance -= amount
        
        print(f"{transaction_type.capitalize()} of ${amount:.2f} successful!")

    def show_transactions(self):
        print(f"\n{'ID':<5} {'Date':<20} {'Type':<12} {'Amount':<12} {'Description':<20}")
        print("-" * 75)
        for t in self.transactions:
            print(f"{t.transaction_id:<5} {t.date:<20} {t.transaction_type:<12} ${t.amount:<11.2f} {t.description:<20}")
        print(f"\nCurrent Balance: ${self.balance:.2f}")

    def show_by_type(self, transaction_type):
        filtered = [t for t in self.transactions if t.transaction_type.lower() == transaction_type.lower()]
        print(f"\n--- {transaction_type.capitalize()}s ---")
        total = 0
        for t in filtered:
            print(f"{t.date}: ${t.amount:.2f} - {t.description}")
            total += t.amount
        print(f"Total {transaction_type.capitalize()}s: ${total:.2f}")

    def get_total_deposits(self):
        return sum(t.amount for t in self.transactions if t.transaction_type.lower() == 'deposit')

    def get_total_withdrawals(self):
        return sum(t.amount for t in self.transactions if t.transaction_type.lower() == 'withdrawal')

    def show_summary(self):
        print("\n=== Account Summary ===")
        print(f"Total Deposits:    ${self.get_total_deposits():,.2f}")
        print(f"Total Withdrawals: ${self.get_total_withdrawals():,.2f}")
        print(f"Current Balance:   ${self.balance:,.2f}")

    def analyze_spending(self):
        withdrawals = [t for t in self.transactions if t.transaction_type.lower() == 'withdrawal']
        if not withdrawals:
            print("No withdrawals to analyze!")
            return
        
        print("\n=== Spending Analysis ===")
        avg_withdrawal = sum(t.amount for t in withdrawals) / len(withdrawals)
        max_withdrawal = max(withdrawals, key=lambda t: t.amount)
        min_withdrawal = min(withdrawals, key=lambda t: t.amount)
        
        print(f"Average Withdrawal: ${avg_withdrawal:.2f}")
        print(f"Largest Withdrawal: ${max_withdrawal.amount:.2f} on {max_withdrawal.date}")
        print(f"Smallest Withdrawal: ${min_withdrawal.amount:.2f} on {min_withdrawal.date}")

    def run(self):
        while True:
            print("\n=== Bank Transaction Analyzer ===")
            print("1. Deposit")
            print("2. Withdrawal")
            print("3. View All Transactions")
            print("4. View Deposits")
            print("5. View Withdrawals")
            print("6. Account Summary")
            print("7. Spending Analysis")
            print("8. Exit")
            
            choice = input("Enter choice: ")
            
            if choice == '1':
                try:
                    amount = float(input("Enter deposit amount: "))
                    desc = input("Description (optional): ")
                    self.add_transaction('deposit', amount, desc)
                except ValueError:
                    print("Invalid amount!")
            elif choice == '2':
                try:
                    amount = float(input("Enter withdrawal amount: "))
                    if amount > self.balance:
                        print(f"Insufficient balance! Current: ${self.balance:.2f}")
                    else:
                        desc = input("Description (optional): ")
                        self.add_transaction('withdrawal', amount, desc)
                except ValueError:
                    print("Invalid amount!")
            elif choice == '3':
                self.show_transactions()
            elif choice == '4':
                self.show_by_type('deposit')
            elif choice == '5':
                self.show_by_type('withdrawal')
            elif choice == '6':
                self.show_summary()
            elif choice == '7':
                self.analyze_spending()
            elif choice == '8':
                break
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    analyzer = BankTransactionAnalyzer()
    analyzer.run()
