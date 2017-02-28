#!/usr/bin/env python3
"""
Save-IT Trading Simulator.

Module C from the lesson plan: "Fees and Frictions Reality Check."

Students start with $1000 and make "trades" based on sentiment
scores. Every trade costs 1% exchange fee + 0.5% slippage.
Most students discover that even with a "good" AI, fees eat
their profits when they trade too often.

The lesson: investing > day trading for most people.
"""

import random


class TradingSimulator:
    """Simple portfolio simulator with realistic fee structure."""

    def __init__(self, starting_balance=1000.0):
        self.balance = starting_balance
        self.starting_balance = starting_balance
        self.position = 0.0        # How much crypto we hold (in dollars)
        self.trade_count = 0
        self.total_fees_paid = 0.0
        self.history = []

    def buy(self, amount):
        """Buy crypto. Deducts exchange fee and slippage."""
        if amount > self.balance:
            amount = self.balance

        if amount <= 0:
            print("  Nothing to buy with.")
            return

        # Real-world costs that most beginners ignore
        exchange_fee = amount * 0.01    # 1% exchange fee
        slippage = amount * 0.005       # 0.5% slippage (price moves against you)
        total_cost = exchange_fee + slippage
        actual_amount = amount - total_cost

        self.balance -= amount
        self.position += actual_amount
        self.trade_count += 1
        self.total_fees_paid += total_cost

        self.history.append(("BUY", amount, total_cost))
        print("  Bought ${:.2f} of crypto (fees: ${:.2f})".format(
            actual_amount, total_cost))

    def sell(self, amount=None):
        """Sell crypto. Also costs fees."""
        if amount is None:
            amount = self.position

        if amount > self.position:
            amount = self.position

        if amount <= 0:
            print("  Nothing to sell.")
            return

        exchange_fee = amount * 0.01
        slippage = amount * 0.005
        total_cost = exchange_fee + slippage
        actual_return = amount - total_cost

        self.position -= amount
        self.balance += actual_return
        self.trade_count += 1
        self.total_fees_paid += total_cost

        self.history.append(("SELL", amount, total_cost))
        print("  Sold ${:.2f} of crypto (fees: ${:.2f})".format(
            amount, total_cost))

    def simulate_price_change(self):
        """Random market movement between -5% and +5%.

        This is where students see that the market doesn't care
        about their feelings or their AI's prediction.
        """
        change = random.uniform(-0.05, 0.05)
        old_position = self.position
        self.position *= (1 + change)
        delta = self.position - old_position

        direction = "UP" if change > 0 else "DOWN"
        print("  Market moved {}: {:.1%} (${:+.2f})".format(
            direction, change, delta))

    def print_status(self):
        """Print current portfolio status."""
        total = self.balance + self.position
        profit = total - self.starting_balance
        profit_pct = (profit / self.starting_balance) * 100

        print()
        print("  Portfolio Status")
        print("  " + "-" * 35)
        print("  Cash:           ${:.2f}".format(self.balance))
        print("  Crypto held:    ${:.2f}".format(self.position))
        print("  Total value:    ${:.2f}".format(total))
        print("  Profit/Loss:    ${:+.2f} ({:+.1f}%)".format(profit, profit_pct))
        print("  Trades made:    {}".format(self.trade_count))
        print("  Total fees:     ${:.2f}".format(self.total_fees_paid))
        print("  " + "-" * 35)

        if self.total_fees_paid > abs(profit):
            print("  ** Your fees are bigger than your profit. **")
            print("  ** This is why day trading usually loses money. **")
        print()

    def print_lesson(self):
        """Print the financial literacy lesson summary."""
        total = self.balance + self.position
        profit = total - self.starting_balance

        print()
        print("=" * 50)
        print("  SAVE-IT LESSON SUMMARY")
        print("=" * 50)
        print()
        print("  You started with: ${:.2f}".format(self.starting_balance))
        print("  You ended with:   ${:.2f}".format(total))
        print("  You made {} trades".format(self.trade_count))
        print("  You paid ${:.2f} in fees".format(self.total_fees_paid))
        print()

        if self.trade_count > 5:
            print("  You traded A LOT. Each trade costs 1.5% in fees.")
            print("  Even if your AI was right, the fees ate your gains.")
            print()
            print("  KEY LESSON: Trading too often is a losing strategy.")
            print("  Most successful investors buy and HOLD for years,")
            print("  not days.")
        elif profit > 0:
            print("  Nice! You made money. But ask yourself:")
            print("  - Was that skill or luck?")
            print("  - Would it work the same way next time?")
            print("  - What if the market crashed 20% in one day?")
        else:
            print("  You lost money. That's OK - that's what this")
            print("  simulator is for. Better to learn here than")
            print("  with real money.")

        print()
        print("  REMEMBER: Investing is not gambling ONLY when you")
        print("  have a plan, understand the risks, and never invest")
        print("  money you can't afford to lose.")
        print()


def interactive():
    """Interactive trading simulator for classroom use."""
    print("Save-IT Trading Simulator")
    print("=" * 40)
    print("You have $1000. Make trades based on sentiment.")
    print("Every trade costs 1% fee + 0.5% slippage.")
    print()
    print("Commands: buy [amount], sell [amount], status, next (market move), quit")
    print()

    sim = TradingSimulator()
    sim.print_status()
    rounds = 0

    while True:
        try:
            cmd = input("Trade > ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            break

        if not cmd or cmd == "quit":
            break

        parts = cmd.split()
        action = parts[0]

        if action == "buy":
            amount = float(parts[1]) if len(parts) > 1 else sim.balance
            sim.buy(amount)

        elif action == "sell":
            amount = float(parts[1]) if len(parts) > 1 else None
            sim.sell(amount)

        elif action == "status":
            sim.print_status()

        elif action == "next":
            sim.simulate_price_change()
            rounds += 1

        else:
            print("  Unknown command. Try: buy, sell, status, next, quit")

        if rounds > 0 and rounds % 3 == 0:
            sim.print_status()

    sim.print_lesson()


if __name__ == "__main__":
    interactive()
