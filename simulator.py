#!/usr/bin/env python3
"""
Save-IT Trading Simulator.

Students start with $1000 and make trades. Every trade
costs 1% exchange fee + 0.5% slippage.
"""

import random


class TradingSimulator:
    def __init__(self, starting_balance=1000.0):
        self.balance = starting_balance
        self.starting_balance = starting_balance
        self.position = 0.0
        self.trade_count = 0
        self.total_fees_paid = 0.0
        self.history = []

    def buy(self, amount):
        if amount > self.balance:
            amount = self.balance
        if amount <= 0:
            print("  Nothing to buy with.")
            return
        exchange_fee = amount * 0.01
        slippage = amount * 0.005
        total_cost = exchange_fee + slippage
        actual_amount = amount - total_cost
        self.balance -= amount
        self.position += actual_amount
        self.trade_count += 1
        self.total_fees_paid += total_cost
        print("  Bought ${:.2f} of crypto (fees: ${:.2f})".format(
            actual_amount, total_cost))

    def sell(self, amount=None):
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
        print("  Sold ${:.2f} of crypto (fees: ${:.2f})".format(
            amount, total_cost))

    def simulate_price_change(self):
        change = random.uniform(-0.05, 0.05)
        old_position = self.position
        self.position *= (1 + change)
        delta = self.position - old_position
        direction = "UP" if change > 0 else "DOWN"
        print("  Market moved {}: {:.1%} (${:+.2f})".format(
            direction, change, delta))

    def print_status(self):
        total = self.balance + self.position
        profit = total - self.starting_balance
        print()
        print("  Cash: ${:.2f}  Crypto: ${:.2f}  Total: ${:.2f}  P/L: ${:+.2f}".format(
            self.balance, self.position, total, profit))
        print("  Trades: {}  Fees: ${:.2f}".format(
            self.trade_count, self.total_fees_paid))
        print()


if __name__ == "__main__":
    print("Save-IT Trading Simulator")
    print("=" * 40)
    print("Commands: buy [amt], sell [amt], status, next, quit")

    sim = TradingSimulator()
    sim.print_status()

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
        else:
            print("  Unknown command.")
