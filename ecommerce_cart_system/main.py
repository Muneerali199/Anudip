class Product:
    def __init__(self, id, name, price):
        self.id = id
        self.name = name
        self.price = price

    def __repr__(self):
        return f"{self.name} - ${self.price:.2f}"


class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def total(self):
        return self.product.price * self.quantity


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_product(self, product, quantity=1):
        for item in self.items:
            if item.product.id == product.id:
                item.quantity += quantity
                return
        self.items.append(CartItem(product, quantity))

    def remove_product(self, product_id):
        self.items = [item for item in self.items if item.product.id != product_id]

    def update_quantity(self, product_id, quantity):
        for item in self.items:
            if item.product.id == product_id:
                item.quantity = quantity
                return

    def get_total(self):
        return sum(item.total() for item in self.items)

    def display(self):
        print(f"\n{'ID':<5} {'Product':<20} {'Price':<10} {'Qty':<5} {'Total':<10}")
        print("-" * 55)
        for item in self.items:
            print(f"{item.product.id:<5} {item.product.name:<20} ${item.product.price:<9.2f} {item.quantity:<5} ${item.total():<9.2f}")
        print("-" * 55)
        print(f"{'TOTAL':<41} ${self.get_total():<9.2f}")


class ECommerceSystem:
    def __init__(self):
        self.products = [
            Product(1, "Laptop", 999.99),
            Product(2, "Smartphone", 499.99),
            Product(3, "Headphones", 79.99),
            Product(4, "Keyboard", 49.99),
            Product(5, "Mouse", 29.99),
            Product(6, "Monitor", 299.99),
            Product(7, "USB Cable", 9.99),
            Product(8, "Webcam", 69.99),
        ]
        self.cart = ShoppingCart()

    def show_products(self):
        print(f"\n{'ID':<5} {'Product':<20} {'Price':<10}")
        print("-" * 38)
        for p in self.products:
            print(f"{p.id:<5} {p.name:<20} ${p.price:<9.2f}")

    def add_to_cart(self):
        self.show_products()
        try:
            pid = int(input("\nEnter Product ID: "))
            qty = int(input("Enter quantity: "))
            product = next((p for p in self.products if p.id == pid), None)
            if product:
                self.cart.add_product(product, qty)
                print(f"Added {qty} x {product.name} to cart!")
            else:
                print("Product not found!")
        except ValueError:
            print("Invalid input!")

    def run(self):
        while True:
            print("\n=== E-Commerce Cart System ===")
            print("1. View Products")
            print("2. Add to Cart")
            print("3. Remove from Cart")
            print("4. Update Quantity")
            print("5. View Cart")
            print("6. Checkout")
            print("7. Exit")
            
            choice = input("Enter choice: ")
            
            if choice == '1':
                self.show_products()
            elif choice == '2':
                self.add_to_cart()
            elif choice == '3':
                try:
                    pid = int(input("Enter Product ID to remove: "))
                    self.cart.remove_product(pid)
                    print("Item removed!")
                except ValueError:
                    print("Invalid input!")
            elif choice == '4':
                try:
                    pid = int(input("Enter Product ID: "))
                    qty = int(input("Enter new quantity: "))
                    self.cart.update_quantity(pid, qty)
                    print("Quantity updated!")
                except ValueError:
                    print("Invalid input!")
            elif choice == '5':
                self.cart.display()
            elif choice == '6':
                total = self.cart.get_total()
                print(f"\nCheckout Total: ${total:.2f}")
                print("Thank you for shopping!")
                self.cart.items = []
            elif choice == '7':
                break
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    system = ECommerceSystem()
    system.run()
