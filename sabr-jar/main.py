import jar


def add_item(items):
    name = input("What do you want to buy? ").strip()
    if name == "":
        print("Name can't be empty.")
        return

    try:
        price = float(input("Price (Rs.): "))
    except ValueError:
        print("Please enter a number.")
        return

    if not 0 < price < float("inf"):
        print("Please enter a valid price.")
        return

    item = jar.new_item(name, price)
    items.append(item)
    jar.save_items(items)
    print(f"Added! Wait {jar.waiting_days(price)} day(s) before you decide.")


def show_items(items):
    if not items:
        print("Your jar is empty.")
        return

    for item in items:
        info = item["status"]
        if info == "waiting":
            left = jar.days_left(item)
            info = f"{left} day(s) left" if left > 0 else "ready to decide"
        print(f"- {item['name']} | Rs.{item['price']:.2f} | {info}")


def decide(items):
    ready = []
    for item in items:
        if item["status"] == "waiting" and jar.days_left(item) == 0:
            ready.append(item)

    if not ready:
        print("Nothing is ready yet. Sabr karo :)")
        return

    for item in ready:
        print(f"\n{item['name']} (Rs.{item['price']:.2f})")
        answer = input("Do you still want it? (y/n, Enter to skip for now): ")
        answer = answer.strip().lower()
        if answer == "y":
            item["status"] = "bought"
        elif answer == "n":
            item["status"] = "dropped"
            print(f"Nice! You saved Rs.{item['price']:.2f}")

    jar.save_items(items)


def show_stats(items):
    print(f"Money saved : Rs.{jar.total_by_status(items, 'dropped'):.2f}")
    print(f"Money spent : Rs.{jar.total_by_status(items, 'bought'):.2f}")
    print(f"Still waiting: Rs.{jar.total_by_status(items, 'waiting'):.2f}")


def main():
    items = jar.load_items()

    while True:
        print("\n===== SABR JAR =====")
        print("1. Add something I want")
        print("2. See my jar")
        print("3. Decide on ready items")
        print("4. My stats")
        print("5. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            add_item(items)
        elif choice == "2":
            show_items(items)
        elif choice == "3":
            decide(items)
        elif choice == "4":
            show_stats(items)
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
