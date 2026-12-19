# Name: Kuljeet Choure
# Roll Number: RU-25-10712
# Unit: Unit 2
# Question Number: 2.1 - Modular Retail Inventory & Billing System

"""Main driver script for managing nested dictionary inventory, list-based
shopping cart, set-based promotional tracking, and timestamped invoices."""

import datetime
import math
import billing_utils


def create_initial_inventory() -> dict[str, dict]:
    """Return initial store inventory stored as nested dictionaries."""
    return {
        "E101": {"name": "Wireless Mouse", "price": 799.0, "stock": 15, "category": "Electronics"},
        "E102": {"name": "Mechanical Keyboard", "price": 2499.0, "stock": 8, "category": "Electronics"},
        "S201": {"name": "Ruled Notebook Pack", "price": 240.0, "stock": 30, "category": "Stationery"},
        "S202": {"name": "Gel Pen Set", "price": 180.0, "stock": 25, "category": "Stationery"},
        "A301": {"name": "Laptop Sleeve", "price": 950.0, "stock": 12, "category": "Accessories"},
        "G401": {"name": "Ceramic Coffee Mug", "price": 350.0, "stock": 20, "category": "Home"},
    }


def display_inventory(inventory: dict[str, dict]) -> None:
    """Display current inventory table."""
    print("\n" + "-" * 64)
    print(f"{'Code':<8} {'Product Name':<22} {'Category':<14} {'Price(Rs)':>10} {'Stock':>6}")
    print("-" * 64)
    for code, details in inventory.items():
        promo_tag = "*" if code in billing_utils.PROMOTIONAL_CODES else " "
        print(
            f"{code + promo_tag:<8} {details['name']:<22} {details['category']:<14} "
            f"{details['price']:>10.2f} {details['stock']:>6}"
        )
    print("-" * 64)
    print("(* denotes promotional item eligible for +3% bonus discount)")


def add_to_cart(inventory: dict[str, dict], cart: list[dict]) -> None:
    """Add an inventory item and quantity to the list-based shopping cart."""
    code = input("Enter item code to add (e.g. E101): ").strip().upper()
    if code not in inventory:
        print(f"Item code '{code}' not found in inventory.")
        return

    item = inventory[code]
    if item["stock"] <= 0:
        print(f"'{item['name']}' is currently out of stock.")
        return

    try:
        qty = int(input(f"Enter quantity (available {item['stock']}): ").strip())
    except ValueError:
        print("Invalid quantity. Please enter a whole number.")
        return

    if qty <= 0 or qty > item["stock"]:
        print(f"Quantity must be between 1 and {item['stock']}.")
        return

    item["stock"] -= qty
    for entry in cart:
        if entry["code"] == code:
            entry["qty"] += qty
            print(f"Updated '{item['name']}' quantity in cart to {entry['qty']}.")
            return

    cart.append({
        "code": code,
        "name": item["name"],
        "category": item["category"],
        "price": item["price"],
        "qty": qty,
    })
    print(f"Added {qty} x '{item['name']}' to cart.")


def remove_from_cart(inventory: dict[str, dict], cart: list[dict]) -> None:
    """Remove an item completely from cart and restore its stock."""
    if not cart:
        print("Your cart is currently empty.")
        return

    code = input("Enter item code to remove from cart: ").strip().upper()
    for idx, entry in enumerate(cart):
        if entry["code"] == code:
            inventory[code]["stock"] += entry["qty"]
            removed = cart.pop(idx)
            print(f"Removed '{removed['name']}' and restored {removed['qty']} units to stock.")
            return
    print(f"Item code '{code}' is not in your cart.")


def show_cart_and_sets(cart: list[dict]) -> None:
    """Display current cart items and set-based promotional category insights."""
    if not cart:
        print("\nCart is empty.")
        return

    purchased_categories = {item["category"] for item in cart}
    purchased_codes = {item["code"] for item in cart}
    promo_info = billing_utils.analyze_promotions(purchased_categories, purchased_codes)

    print("\n--- Current Shopping Cart ---")
    for item in cart:
        print(f"  {item['code']} | {item['name']} ({item['category']}) x {item['qty']} @ Rs.{item['price']:.2f}")
    print(f"Unique Categories in Cart  : {sorted(purchased_categories)}")
    print(f"Matched Promo Categories   : {sorted(promo_info['matched_categories']) or 'None'}")
    print(f"Missed Promo Categories    : {sorted(promo_info['missed_promo_categories']) or 'None'}")


def checkout(cart: list[dict]) -> None:
    """Generate and print the final timestamped invoice, then clear cart."""
    if not cart:
        print("\nCannot checkout: your cart is empty.")
        return

    purchased_categories = {item["category"] for item in cart}
    purchased_codes = {item["code"] for item in cart}
    promo_analysis = billing_utils.analyze_promotions(purchased_categories, purchased_codes)
    totals = billing_utils.calculate_bill_totals(cart, promo_analysis["matched_promo_codes"])

    # Use standard library math and datetime explicitly in driver summary
    total_units = sum(item["qty"] for item in cart)
    avg_unit_cost = math.fsum(item["price"] * item["qty"] for item in cart) / total_units
    invoice_time = datetime.datetime.now()

    print(billing_utils.format_invoice(cart, totals, promo_analysis, invoice_time))
    print(f"Summary: {total_units} total units | Average unit spend: Rs. {avg_unit_cost:.2f}")
    cart.clear()


def main() -> None:
    """Run the interactive retail inventory and billing menu."""
    inventory = create_initial_inventory()
    cart: list[dict] = []

    while True:
        print("\n" + "=" * 50)
        print("   UNIT 2.1: RETAIL INVENTORY & BILLING SYSTEM")
        print("=" * 50)
        print("  1. View Store Inventory")
        print("  2. Add Item to Cart")
        print("  3. Remove Item from Cart")
        print("  4. View Cart & Category Set Analysis")
        print("  5. Checkout & Print Timestamped Invoice")
        print("  6. Exit")
        print("=" * 50)

        choice = input("Enter your choice (1-6): ").strip()
        if choice == "1":
            display_inventory(inventory)
        elif choice == "2":
            add_to_cart(inventory, cart)
        elif choice == "3":
            remove_from_cart(inventory, cart)
        elif choice == "4":
            show_cart_and_sets(cart)
        elif choice == "5":
            checkout(cart)
        elif choice == "6":
            print("Thank you for using the Modular Retail Billing System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
