from shop import Shop


class User:
    def __init__(self, shop: Shop):
        self.shop = shop
        self.username = None
        self.cart = {}

    def sign_up(self):
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()

        if not username or not password:
            print("Username and password cannot be empty.")
            return

        users = self.shop.load_users()
        if any(u.get("username", "").lower() == username.lower() for u in users):
            print("This username already exists.")
            return

        users.append({"username": username, "password": password})
        self.shop.save_users(users)
        print("Sign up successful.")

    def login(self):
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()

        users = self.shop.load_users()
        for account in users:
            if account.get("username") == username and account.get("password") == password:
                self.username = username
                self.cart = {}
                print(f"Welcome, {username}!")
                return True

        print("Incorrect username or password, or account is not registered.")
        return False

    def menu(self):
        while True:
            print("\n✮✮✮✮✮✮ Shop Menu ✮✮✮✮✮✮")
            print("1. Show Products")
            print("2. Add to Cart")
            print("3. Show Cart")
            print("4. Remove from Cart")
            print("5. Checkout")
            print("6. Purchase History")
            print("7. Logout")

            choice = input("Enter your choice: ").strip()
            if choice == "1":
                self.shop.show_products()
            elif choice == "2":
                self.add_to_cart()
            elif choice == "3":
                self.shop.show_cart(self.cart)
            elif choice == "4":
                self.remove_from_cart()
            elif choice == "5":
                self.checkout()
            elif choice == "6":
                self.shop.show_user_orders(self.username)
            elif choice == "7":
                self.cart.clear()
                self.username = None
                print("User logged out.")
                break
            else:
                print("Invalid choice.")

    def add_to_cart(self):
        try:
            product_id = int(input("Enter product ID: "))
            quantity = int(input("Enter quantity: "))
            self.shop.add_product_to_cart(self.cart, product_id, quantity)
            print("Product added to cart.")
        except ValueError as error:
            print(f"Error: {error}")

    def remove_from_cart(self):
        try:
            product_id = int(input("Enter product ID: "))
        except ValueError:
            print("Please enter a valid numeric ID.")
            return

        if product_id in self.cart:
            del self.cart[product_id]
            print("Product removed from cart.")
        else:
            print("Product does not exist in your cart.")

    def checkout(self):
        total = self.shop.show_cart(self.cart)
        if not self.cart:
            return

        print(f"Total Price: {total}")
        confirm = input("Confirm purchase? (y/n): ").strip().lower()
        if confirm == "y":
            try:
                final_total = self.shop.checkout(self.username, self.cart)
                print(f"Purchase completed successfully. Paid total: {final_total}")
            except ValueError as error:
                print(f"Checkout error: {error}")
        elif confirm == "n":
            print("Purchase cancelled.")
        else:
            print("Please enter y or n.")
