from controllers.order_controller import OrderController


class UMLApplication:

    def __init__(self):
        self.controller = OrderController()

    def run(self):

        while True:
            print("\n===== UML Architecture Mapping =====")
            print("1. Add User")
            print("2. Create Order")
            print("3. View Users")
            print("4. View Orders")
            print("5. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.controller.add_user()

            elif choice == "2":
                self.controller.create_order()

            elif choice == "3":
                self.controller.view_users()

            elif choice == "4":
                self.controller.view_orders()

            elif choice == "5":
                print("Application closed successfully!")
                break

            else:
                print("Error: Invalid choice!")
                print("Please enter a number between 1 and 5.")


if __name__ == "__main__":
    app = UMLApplication()
    app.run()