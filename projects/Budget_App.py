class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def get_balance(self):
        return sum(item["amount"] for item in self.ledger)

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {category.name}")
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def __str__(self):
        title = f"{self.name:*^30}\n"
        lines = ""

        for item in self.ledger:
            desc = item["description"][:23]
            amt = f"{item['amount']:.2f}"
            lines += f"{desc:<23}{amt:>7}\n"

        total = f"Total: {self.get_balance():.2f}"
        return title + lines + total


def create_spend_chart(categories):
    spent = []

    for cat in categories:
        total = 0
        for item in cat.ledger:
            if item["amount"] < 0:
                total += -item["amount"]
        spent.append(total)

    total_spent = sum(spent)

    percentages = []
    for s in spent:
        percentages.append(int((s / total_spent) * 100) // 10 * 10)

    chart = "Percentage spent by category\n"

    # bars
    for i in range(100, -1, -10):
        line = f"{i:>3}|"
        for p in percentages:
            if p >= i:
                line += " o "
            else:
                line += "   "
        chart += line + " \n"

    # separator line (IMPORTANT FIX)
    chart += "    " + "-" * (3 * len(categories) + 1) + "\n"

    # vertical names (IMPORTANT FIX)
    max_len = max(len(c.name) for c in categories)

    for i in range(max_len):
        line = "     "
        for idx, c in enumerate(categories):
            if i < len(c.name):
                line += c.name[i]
            else:
                line += " "

            # spacing rule: 2 spaces after each category except last gets 2 extra spaces too
            if idx != len(categories) - 1:
                line += "  "
            else:
                line += "  "

        chart += line + "\n"

    return chart.rstrip("\n")
