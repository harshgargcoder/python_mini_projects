from datetime import datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


TAX_RATE = Decimal("0.05")
MONEY = Decimal("0.01")


def money(value):
    return Decimal(value).quantize(MONEY, rounding=ROUND_HALF_UP)


def get_price(item):
    while True:
        try:
            price = Decimal(input(f"Enter the price of {item}: $"))

            if price < 0:
                raise ValueError

            return price

        except (InvalidOperation, ValueError):
            print("Please enter a valid price.")


def get_quantity(item):
    while True:
        try:
            quantity = int(input(f"Enter the quantity of {item}: "))

            if quantity <= 0:
                raise ValueError

            return quantity

        except ValueError:
            print("Please enter a whole number greater than 0.")


def print_receipt(items):
    subtotal = sum(
        (item["total"] for item in items),
        Decimal("0")
    )

    tax = money(subtotal * TAX_RATE)
    total = money(subtotal + tax)

    print("\n" + "=" * 45)
    print("              GROCERY STORE")
    print(datetime.now().strftime("              %Y-%m-%d %H:%M"))
    print("=" * 45)

    print(f"{'ITEM':<20}{'QTY':>5}{'PRICE':>9}{'TOTAL':>11}")
    print("-" * 45)

    for item in items:
        print(
            f"{item['name'][:20]:<20}"
            f"{item['quantity']:>5}"
            f"${money(item['price']):>8.2f}"
            f"${money(item['total']):>10.2f}"
        )

    print("-" * 45)
    print(f"{'Subtotal:':>34} ${money(subtotal):>8.2f}")
    print(f"{'Tax (5%):':>34} ${tax:>8.2f}")
    print(f"{'TOTAL:':>34} ${total:>8.2f}")
    print("=" * 45)

    while True:
        try:
            payment_text = input(
                f"Amount paid, total is ${total:.2f} "
                "(or type 'quit'): $"
            ).strip()

            if payment_text.lower() in {"quit", "exit"}:
                print("Checkout cancelled. Goodbye!")
                return

            payment = Decimal(payment_text)

            if payment < total:
                print(f"Please pay at least ${total:.2f}.")
                continue

            change = money(payment - total)

            print(f"Change: ${change:.2f}")
            print("Thank you for shopping with us!")
            break

        except InvalidOperation:
            print("Please enter a valid payment amount.")


def main():
    items = []

    print("Welcome to the Grocery Store")
    print("Type 'done' when you have finished adding items.\n")

    while True:
        item_name = input(
            "Enter the grocery item or type 'done': "
        ).strip()

        if item_name.lower() == "done":
            break

        if item_name == "":
            print("Item name cannot be empty.")
            continue

        price = get_price(item_name)
        quantity = get_quantity(item_name)

        total_price = price * quantity

        items.append({
            "name": item_name,
            "price": price,
            "quantity": quantity,
            "total": total_price
        })

        print(
            f"Added {quantity} x {item_name} "
            f"for ${money(total_price):.2f}\n"
        )

    if items:
        print_receipt(items)
    else:
        print("No items were added. Goodbye!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram stopped. Goodbye!")
