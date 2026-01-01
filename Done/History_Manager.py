class BrowsingHistory:
    def __init__(self):
        self.history = []
        self.current_page = None

    def visit_page(self, url):
        '''When a new page is visited, add it to the history'''
        if self.current_page is not None:
            self.history.append(self.current_page)
        self.current_page = url

    def go_back(self):
        '''Go back to the previous page in history'''
        if self.history:
            self.current_page = self.history.pop()
            return self.current_page
        else:
            return "No previous page in history"

    def go_forward(self):
        '''Go forward to the next page in history'''
        if self.current_page:
            return self.current_page
        else:
            return "No forward page in history"

    def view_history(self):
        '''Display the browsing history'''
        if not self.history:
            print("Browsing history is empty.")
        else:
            print("Browsing History:")
            for idx, page in enumerate(self.history, start=1):
                print(f"{idx}. {page}")
            print(f"Current Page: {self.current_page}")
history = BrowsingHistory()
print("Options:")
print("1. Visit a new page")
print("2. Go back")
print("3. Go forward")
print("4. View history")
print("5. Exit")
while True:
    choice = input("Enter your choice: ")
    if choice == "1":
        url = input("Enter the URL of the page you want to visit: ")
        history.visit_page(url)
        print(f"Visited page: {url}")
    elif choice == "2":
        result = history.go_back()
        print(f"Current page: {result}")
    elif choice == "3":
        result = history.go_forward()
        print(f"Current page: {result}")
    elif choice == "4":
        history.view_history()
    elif choice == "5":
        print("Exiting the browsing history program.")
        break
    else:
        print("Invalid choice. Please select a valid option.")
class transactionHistory:
    def __init__(self):
        self.history = []
    def add_transaction(self, amount, description):
        transaction = {
            'amount': amount,
            'description': description
        }
        self.history.append(transaction)
    def get_balance(self):
        balance = 0
        for transaction in self.history:
            balance += transaction['amount']
        return balance
    def view_history(self):
        for idx, transaction in enumerate(self.history, 1):
            print(f"Transaction {idx}: {transaction['description']} - Amount: {transaction['amount']}")
history = transactionHistory()
history.add_transaction(100, "Initial deposit")
history.add_transaction(-50, "Groceries")
history.add_transaction(200, "Paycheck")
history.view_history()
print(f"Current Balance: {history.get_balance()}")