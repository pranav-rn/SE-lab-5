"""
Inventory management system for tracking stock items.

This module provides functions to add, remove, and query inventory items,
as well as save and load inventory data from JSON files.
"""

import json
from datetime import datetime


class InventorySystem:
    """Manages inventory stock data and operations."""

    def __init__(self):
        """Initialize an empty inventory system."""
        self.stock_data = {}

    def add_item(self, item="default", qty=0, logs=None):
        """
        Add quantity to an item in stock.

        Args:
            item: Item name (string)
            qty: Quantity to add (integer)
            logs: Optional list to append log messages to

        Returns:
            None
        """
        if logs is None:
            logs = []

        if not item or not isinstance(item, str):
            return

        if not isinstance(qty, int) or qty < 0:
            return

        self.stock_data[item] = self.stock_data.get(item, 0) + qty
        logs.append(f"{datetime.now()}: Added {qty} of {item}")

    def remove_item(self, item, qty):
        """
        Remove quantity from an item in stock.

        Args:
            item: Item name (string)
            qty: Quantity to remove (integer)

        Returns:
            None
        """
        try:
            if not isinstance(item, str) or not isinstance(qty, int):
                return

            if item not in self.stock_data:
                return

            self.stock_data[item] -= qty
            if self.stock_data[item] <= 0:
                del self.stock_data[item]
        except KeyError:
            print(f"Warning: Item '{item}' not found in inventory")

    def get_qty(self, item):
        """
        Get the current quantity of an item.

        Args:
            item: Item name (string)

        Returns:
            int: Current quantity of the item, or 0 if not found
        """
        return self.stock_data.get(item, 0)

    def load_data(self, file="inventory.json"):
        """
        Load inventory data from a JSON file.

        Args:
            file: Path to the JSON file (default: 'inventory.json')

        Returns:
            None
        """
        try:
            with open(file, "r", encoding="utf-8") as f:
                self.stock_data = json.load(f)
        except FileNotFoundError:
            msg = f"Warning: File '{file}' not found. "
            msg += "Starting with empty inventory."
            print(msg)
            self.stock_data = {}
        except json.JSONDecodeError:
            msg = f"Error: Invalid JSON in '{file}'. "
            msg += "Starting with empty inventory."
            print(msg)
            self.stock_data = {}

    def save_data(self, file="inventory.json"):
        """
        Save current inventory data to a JSON file.

        Args:
            file: Path to the JSON file (default: 'inventory.json')

        Returns:
            None
        """
        try:
            with open(file, "w", encoding="utf-8") as f:
                json.dump(self.stock_data, f, indent=2)
        except IOError as e:
            print(f"Error saving inventory: {e}")

    def print_data(self):
        """
        Print a report of all items in inventory.

        Returns:
            None
        """
        print("Items Report")
        for item, quantity in self.stock_data.items():
            print(f"{item} -> {quantity}")

    def check_low_items(self, threshold=5):
        """
        Find items with quantity below a threshold.

        Args:
            threshold: Minimum quantity threshold (default: 5)

        Returns:
            list: Names of items below the threshold
        """
        result = []
        for item, quantity in self.stock_data.items():
            if quantity < threshold:
                result.append(item)
        return result


def main():
    """Main function to demonstrate inventory system functionality."""
    inventory = InventorySystem()

    inventory.add_item("apple", 10)
    inventory.add_item("banana", 5)
    # Invalid type examples - now properly handled
    inventory.add_item(123, "ten")  # Will be ignored due to validation
    inventory.add_item("orange", -2)  # Will be ignored due to validation

    inventory.remove_item("apple", 3)
    inventory.remove_item("orange", 1)  # Doesn't exist, handled gracefully

    print(f"Apple stock: {inventory.get_qty('apple')}")
    print(f"Low items: {inventory.check_low_items()}")

    inventory.save_data()
    inventory.load_data()
    inventory.print_data()

    # Removed dangerous eval() usage
    print("System ready")


if __name__ == "__main__":
    main()
