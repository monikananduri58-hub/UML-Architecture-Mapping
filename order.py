class Order:

    def __init__(self, order_id, user_id, product, amount):
        self.order_id = order_id
        self.user_id = user_id
        self.product = product
        self.amount = amount

    def display_order(self):
        print("\n--- Order Details ---")
        print("Order ID:", self.order_id)
        print("User ID:", self.user_id)
        print("Product:", self.product)
        print("Amount:", self.amount)