import admin as admin_
from user import User
from shop import Shop


def main():
    shop = Shop()
    admin = admin_.Admin(shop)
    user = User(shop)

    while True:
        print("\n" + "✮" * 10 + " MOtorcycle " + "✮" * 10)
        print("1. Admin")
        print("2. User")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            if admin.login():
                admin.menu()
        elif choice == "2":
            user_menu(user)
        elif choice == "3":
            print("Thank you")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


def user_menu(user):
    while True:
        print("\n✮✮✮✮✮ User Menu ✮✮✮✮✮")
        print("1. Sign Up")
        print("2. Login")
        print("3. Back")

        choice = input("Enter your choice: ").strip()
        if choice == "1":
            user.sign_up()
        elif choice == "2":
            if user.login():
                user.menu()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
