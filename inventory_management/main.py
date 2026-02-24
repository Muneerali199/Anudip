class Product:
    def __init__(self, product_id, name, category, price, quantity):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def total_value(self):
        return self.price * self.quantity

    def is_low_stock(self, threshold=10):
        return self.quantity < threshold


class InventoryManager:
    def __init__(self):
        self.products = {}

    def add_product(self, product_id, name, category, price, quantity):
        self.products[product_id] = Product(product_id, name, category, price, quantity)
        print(f"Product {name} added!")

    def update_quantity(self, product_id, quantity):
        if product_id in self.products:
            self.products[product_id].quantity = quantity
            print("Quantity updated!")
        else:
            print("Product not found!")

    def update_price(self, product_id, price):
        if product_id in self.products:
            self.products[product_id].price = price
            print("Price updated!")
        else:
            print("Product not found!")

    def remove_product(self, product_id):
        if product_id in self.products:
            del self.products[product_id]
            print("Product removed!")
        else:
            print("Product not found!")

    def show_product(self, product_id):
        if product_id in self.products:
            p = self.products[product_id]
            print(f"\nProduct ID: {p.product_id}")
            print(f"Name: {p.name}")
            print(f"Category: {p.category}")
            print(f"Price: ${p.price:.2f}")
            print(f"Quantity: {p.quantity}")
            print(f"Total Value: ${p.total_value():.2f}")
            if p.is_low_stock():
                print("WARNING: Low Stock!")
        else:
            print("Product not found!")

    def show_all_products(self):
        print(f"\n{'ID':<8} {'Name':<20} {'Category':<15} {'Price':<10} {'Qty':<8} {'Value':<10}")
        print("-" * 75)
        for p in self.products.values():
            print(f"{p.product_id:<8} {p.name:<20} {p.category:<15} ${p.price:<9.2f} {p.quantity:<8} ${p.total_value():<9.2f}")

    def show_low_stock(self, threshold=10):
        print(f"\n--- Low Stock Products (Threshold: {threshold}) ---")
        low_stock = [p for p in self.products.values() if p.is_low_stock(threshold)]
        if low_stock:
            for p in low_stock:
                print(f"{p.name}: {p.quantity} units left")
        else:
            print("No low stock products!")

    def show_inventory_value(self):
        total = sum(p.total_value() for p in self.products.values())
        print(f"\nTotal Inventory Value: ${total:,.2f}")

    def search_by_category(self, category):
        results = [p for p in self.products.values() if p.category.lower() == category.lower()]
        if results:
            for p in results:
                print(f"{p.name}: ${p.price:.2f} (Qty: {p.quantity})")
        else:
            print("No products found in this category!")

    def run(self):
        while True:
            print("\n=== Inventory Management ===")
            print("1. Add Product")
            print("2. Update Quantity")
            print("3. Update Price")
            print("4. Remove Product")
            print("5. View Product")
            print("6. View All Products")
            print("7. Low Stock Alert")
            print("8. Total Inventory Value")
            print("9. Search by Category")
            print("10. Exit")
            
            choice = input("Enter choice: ")
            
            if choice == '1':
                pid = input("Product ID: ")
                name = input("Name: ")
                category = input("Category: ")
                try:
                    price = float(input("Price: "))
                    quantity = int(input("Quantity: "))
                    self.add_product(pid, name, category, price, quantity)
                except ValueError:
                    print("Invalid input!")
            elif choice == '2':
                pid = input("Product ID: ")
                try:
                    qty = int(input("New Quantity: "))
                    self.update_quantity(pid, qty)
                except ValueError:
                    print("Invalid input!")
            elif choice == '3':
                pid = input("Product ID: ")
                try:
                    price = float(input("New Price: "))
                    self.update_price(pid, price)
                except ValueError:
                    print("Invalid input!")
            elif choice == '4':
                pid = input("Product ID: ")
                self.remove_product(pid)
            elif choice == '5':
                pid = input("Product ID: ")
                self.show_product(pid)
            elif choice == '6':
                self.show_all_products()
            elif choice == '7':
                try:
                    threshold = int(input("Enter threshold (default 10): "))
                except ValueError:
                    threshold = 10
                self.show_low_stock(threshold)
            elif choice == '8':
                self.show_inventory_value()
            elif choice == '9':
                category = input("Enter category: ")
                self.search_by_category(category)
            elif choice == '10':
                break
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    manager = InventoryManager()
    manager.run()
