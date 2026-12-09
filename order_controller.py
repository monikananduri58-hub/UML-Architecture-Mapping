from models.user import User
from models.order import Order


class OrderController:

    def __init__(self):
        self.users = {}
        self.orders = {}

    def add_user(self):
        user_id = input("Enter User ID: ").strip()
        name = input("Enter User Name: ").strip()
        email = input("Enter Email: ").strip()

        if not user_id or not name or not email:
            print("Error: All user fields are required!")
            return

        if user_id in self.users:
            print("Error: User ID already exists!")
            return

        if "@" not in email or "." not in email:
            print("Error: Please enter a valid email!")
            return

        self.users[user_id] = User(user_id, name, email)
        print("User added successfully!")

    def create_order(self):
        order_id = input("Enter Order ID: ").strip()
        user_id = input("Enter User ID: ").strip()
        product = input("Enter Product Name: ").strip()
        amount = input("Enter Amount: ").strip()

        if not order_id or not user_id or not product or not amount:
            print("Error: All order fields are required!")
            return

        if order_id in self.orders:
            print("Error: Order ID already exists!")
            return

        if user_id not in self.users:
            print("Error: User does not exist!")
            return

        try:
            amount = float(amount)

            if amount <= 0:
                print("Error: Amount must be greater than zero!")
                return

        except ValueError:
            print("Error: Amount must be a valid number!")
            return

        self.orders[order_id] = Order(
            order_id, user_id, product, amount
        )

        print("Order created successfully!")

    def view_users(self):
        if not self.users:
            print("No users found!")
            return

        for user in self.users.values():
            user.display_user()

    def view_orders(self):
        if not self.orders:
            print("No orders found!")
            return

        for order in self.orders.values():
            order.display_order()