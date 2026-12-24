









from utils import line, money, get_number
from calculations import calculate_total
from calculations import calculate_discount

def add_item(order, food, price, quantity):
    for i in range(len(order)):
        if order[i][0] == food and order[i][1] == price:
            order[i][2] += quantity
            return
    order.append([
        food,
        price,
        quantity
    ])

def select_item(items, order):
    if len(items) == 0:
        print("NO MATCHING ITEMS!")
        return
    line()
    for i in range(len(items)):
        print(f"{i + 1}. {items[i][0]} | {money(items[i][1])}")
    print("0. BACK")
    choice = get_number("CHOOSE AN ITEM: ", 0, len(items))
    if choice == 0:
        return
    food, price = items[choice - 1]
    quantity = get_number("QUANTITY (0 TO CANCEL): ", 0, 100)
    if quantity == 0:
        return
    add_item(order, food, price, quantity)
    print("ITEM ADDED:", food)
    print("ITEM SUBTOTAL:", money(price * quantity))
    print("CURRENT TOTAL:", money(calculate_total(order)))

def browse_menu(order, selected_menu):
    line()
    print("MENU CATEGORIES")
    line()
    for i in range(len(selected_menu)):
        print(
            f"{i + 1}. {selected_menu[i][0]}"
        )
    print("0. BACK")
    category = get_number(
        "CHOOSE A CATEGORY: ",
        0,
        len(selected_menu)
    )
    if category != 0:
        print(selected_menu[category - 1][0])
        select_item(
            selected_menu[category - 1][1],
            order
        )

def search_menu(order, selected_menu):
    keyword = input(
        "SEARCH MENU ITEMS: "
    ).strip().lower()
    if keyword == "":
        print("ENTER A SEARCH KEYWORD.")

        return
    results = []
    for i in range(len(selected_menu)):
        for j in range(len(selected_menu[i][1])):
            item = selected_menu[i][1][j]
            if (
                keyword in item[0].lower()
                or keyword in selected_menu[i][0].lower()
            ):

                results.append(item)
    select_item(results, order)

def show_order(order):
    line()
    print("YOUR ORDER")
    line()
    if len(order) == 0:
        print("NO ITEMS ORDERED!")
        return False
    count = 0
    for i in range(len(order)):
        food = order[i][0]
        price = order[i][1]
        quantity = order[i][2]
        subtotal = price * quantity
        print("ITEM:", i + 1)
        print("FOOD:", food)
        print("UNIT PRICE:", money(price))
        print("QUANTITY:", quantity)
        print("SUBTOTAL:", money(subtotal))
        line()
        count += quantity
    total = calculate_total(order)
    percent, discount = calculate_discount(total)
    final_total = total - discount
    line()
    print("ORDER SUMMARY")
    line()
    print("TOTAL ITEMS:", count)
    print("SUBTOTAL:", money(total))
    print("DISCOUNT PERCENTAGE:", str(percent) + "%")
    print("DISCOUNT AMOUNT:", money(discount))
    print("TOTAL SAVINGS:", money(discount))
    print("FINAL AMOUNT:", money(final_total))
    line()
    return True

def edit_order(order):
    if not show_order(order):
        return

    choice = get_number("ITEM NUMBER (0 TO CANCEL): ", 0, len(order))
    if choice == 0:
        return

    item = order[choice - 1]
    quantity = get_number("NEW QUANTITY (0 TO REMOVE): ", 0, max(100, item[2]))
    if quantity == 0:
        order.pop(choice - 1)
        print("ITEM REMOVED.")
    else:
        item[2] = quantity
        print("ORDER UPDATED.")


def clear_order(order):
    if len(order) == 0:
        print("YOUR ORDER IS ALREADY EMPTY.")
        return

    confirm = get_number("CLEAR ALL ITEMS? (1=YES, 0=NO): ", 0, 1)
    if confirm == 1:
        order.clear()
        print("ORDER CLEARED.")
