from shop import Shop


class Admin:
    def __init__(self, shop: Shop):
        self.shop = shop

    def login(self):
        admin_data = self.shop.load_admin()
        username = input("Enter admin username: ").strip()
        password = input("Enter admin password: ").strip()

        if username == admin_data.get("username") and password == admin_data.get("password"):
            print("Admin login successful.")
            return True
        print("try again.")
        return False

    def menu(self):
        while True:
            print("\n✮✮✮✮✮✮ Admin Panel ✮✮✮✮✮✮")
            print("1. Show Products")
            print("2. Add Product")
            print("3. Delete Product")
            print("4. Update Product")
            print("5. Show Users")
            print("6. Show Purchases")
            print("7. Logout")

            choice = input("Enter your choice: ").strip()
            if choice == "1":
                self.shop.show_products()
            elif choice == "2":
                self.add_product()
            elif choice == "3":
                self.delete_product()
            elif choice == "4":
                self.update_product()
            elif choice == "5":
                self.show_users()
            elif choice == "6":
                self.show_purchases()
            elif choice == "7":
                print("Admin logged out.")
                break
            else:
                print("Invalid choice.")

    def add_product(self):
        name = input("Enter product name: ").strip()
        if not name:
            print("Product name cannot be empty.")
            return
        try:
            price = int(input("Enter product price: "))
            quantity = int(input("Enter product quantity: "))
            if price <= 0 or quantity < 0:
                raise ValueError
        except ValueError:
            print("Price must be positive and quantity cannot be negative.")
            return

        products = self.shop.load_products()
        new_id = max((p["id"] for p in products), default=0) + 1
        products.append({
            "id": new_id,
            "name": name,
            "price": price,
            "quantity": quantity
        })
        self.shop.save_products(products)
        print(f"Product added successfully. Product ID: {new_id}")

    def delete_product(self):
        try:
            product_id = int(input("Enter product ID: "))
        except ValueError:
            print("Please enter a valid numeric ID.")
            return

        products = self.shop.load_products()
        updated = [p for p in products if p["id"] != product_id]
        if len(updated) == len(products):
            print("Product not found.")
        else:
            self.shop.save_products(updated)
            print("Product deleted successfully.")

    def update_product(self):
        try:
            product_id = int(input("Enter product ID: "))
        except ValueError:
            print("Please enter a valid numeric ID.")
            return

        products = self.shop.load_products()
        product = next((p for p in products if p["id"] == product_id), None)
        if product is None:
            print("Product not found.")
            return

        while True:
            print("\n1. Update Name")
            print("2. Update Price")
            print("3. Update Quantity")
            print("4. Back")
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                name = input("Enter new name: ").strip()
                if name:
                    product["name"] = name
                    print("Name updated.")
                else:
                    print("Name cannot be empty.")
            elif choice == "2":
                try:
                    price = int(input("Enter new price: "))
                    if price <= 0:
                        raise ValueError
                    product["price"] = price
                    print("Price updated.")
                except ValueError:
                    print("Price must be a positive number.")
            elif choice == "3":
                try:
                    quantity = int(input("Enter new quantity: "))
                    if quantity < 0:
                        raise ValueError
                    product["quantity"] = quantity
                    print("Quantity updated.")
                except ValueError:
                    print("Quantity cannot be negative.")
            elif choice == "4":
                self.shop.save_products(products)
                break
            else:
                print("Invalid choice.")

    def show_users(self):
        users = self.shop.load_users()
        print("\n✮✮✮✮✮✮ Registered Users ✮✮✮✮✮✮")
        if not users:
            print("No registered users.")
            return
        for index, user in enumerate(users, start=1):
            print(f"{index}. {user['username']}")

    def show_purchases(self):
        orders = self.shop.load_orders()
        print("\n✮✮✮✮✮✮ Purchase History ✮✮✮✮✮✮")
        if not orders:
            print("No purchases have been made.")
            return
        for order in orders:
            print(f"\nUsername: {order['username']}")
            for item in order.get("items", []):
                print(
                    f"Product: {item['product']} | "
                    f"Quantity: {item['quantity']} | "
                    f"Total: {item['total']}"
                )
            print(f"Order total: {order['total']}")
