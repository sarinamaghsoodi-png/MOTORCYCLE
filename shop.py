import json
import os


class Shop:
    """Handles JSON storage and shopping operations."""

    def __init__(self):
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.admin_file = os.path.join(self.base_dir, "admin.json")
        self.users_file = os.path.join(self.base_dir, "users.json")
        self.products_file = os.path.join(self.base_dir, "products.json")
        self.orders_file = os.path.join(self.base_dir, "orders.json")
        self._create_files()

    def _create_files(self):
        defaults = {
            self.admin_file: {"username": "mororcycle", "password": "H2"},
            self.users_file: [],
            self.products_file: [
                {"id": 1, "name": "yamaha R7", "price": 9500, "quantity": 4},
                {"id": 2, "name": "yamaha R3", "price": 5500, "quantity": 3},
                {"id": 3, "name": "kawasaki ninja H2", "price": 12000, "quantity": 1}
            ],
            self.orders_file: []
        }
        for path, default_data in defaults.items():
            if not os.path.exists(path):
                self._write(path, default_data)

    @staticmethod
    def _read(path, default):
        try:
            with open(path, "r", encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            return default
        except json.JSONDecodeError:
            print(f"Warning: {os.path.basename(path)} is not valid JSON. Using empty/default data.")
            return default

    @staticmethod
    def _write(path, data):
        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def load_admin(self):
        return self._read(self.admin_file, {})

    def load_users(self):
        return self._read(self.users_file, [])

    def save_users(self, users):
        self._write(self.users_file, users)

    def load_products(self):
        return self._read(self.products_file, [])

    def save_products(self, products):
        self._write(self.products_file, products)

    def load_orders(self):
        return self._read(self.orders_file, [])

    def save_orders(self, orders):
        self._write(self.orders_file, orders)

    def show_products(self):
        products = self.load_products()
        if not products:
            print("No products found.")
            return
        print("\nID\tName\t\tPrice\t\tQuantity")
        print("-" * 65)
        for p in products:
            print(f"{p['id']}\t{p['name']:<14}\t{p['price']}\t\t{p['quantity']}")

    def find_product(self, product_id):
        for product in self.load_products():
            if product["id"] == product_id:
                return product
        return None

    def add_product_to_cart(self, cart, product_id, quantity):
        products = self.load_products()
        product = next((p for p in products if p["id"] == product_id), None)
        if product is None:
            raise ValueError("Product does not exist.")
        if quantity <= 0:
            raise ValueError("Quantity must be a positive number.")
        already_in_cart = cart.get(product_id, 0)
        if already_in_cart + quantity > product["quantity"]:
            raise ValueError("Not enough stock for this quantity.")
        cart[product_id] = already_in_cart + quantity

    def show_cart(self, cart):
        if not cart:
            print("Your shopping cart is empty.")
            return 0
        products = self.load_products()
        total = 0
        print("\nName\t\tQty\tPrice\t\tTotal")
        print("-" * 60)
        for product_id, quantity in cart.items():
            product = next((p for p in products if p["id"] == product_id), None)
            if product:
                line_total = product["price"] * quantity
                total += line_total
                print(f"{product['name']:<14}\t{quantity}\t{product['price']}\t\t{line_total}")
        print("-" * 60)
        print(f"Total: {total}")
        return total

    def checkout(self, username, cart):
        if not cart:
            raise ValueError("Cannot checkout with an empty cart.")

        products = self.load_products()
        total = 0
        order_items = []

        # Check all stock levels before changing any inventory.
        for product_id, quantity in cart.items():
            product = next((p for p in products if p["id"] == product_id), None)
            if product is None:
                raise ValueError(f"Product ID {product_id} no longer exists.")
            if quantity > product["quantity"]:
                raise ValueError(f"Not enough stock for {product['name']}.")
            total += product["price"] * quantity
            order_items.append({
                "product_id": product_id,
                "product": product["name"],
                "quantity": quantity,
                "unit_price": product["price"],
                "total": product["price"] * quantity
            })

        for product in products:
            if product["id"] in cart:
                product["quantity"] -= cart[product["id"]]

        orders = self.load_orders()
        orders.append({
            "username": username,
            "items": order_items,
            "total": total
        })
        self.save_products(products)
        self.save_orders(orders)
        cart.clear()
        return total

    def show_user_orders(self, username):
        orders = self.load_orders()
        found = False
        print("\n========== My Purchase History ==========")
        for order in orders:
            if order.get("username") == username:
                found = True
                for item in order.get("items", []):
                    print(
                        f"Product: {item['product']} | "
                        f"Quantity: {item['quantity']} | "
                        f"Total: {item['total']}"
                    )
        if not found:
            print("You have no purchase history.")
