









from utils import line, money, get_number
from calculations import calculate_total
from calculations import calculate_discount
from calculations import get_discount_code
from calculations import split_bill
from orders import show_order
from tarot import draw_tarot_card

def checkout(order):
    if not show_order(order):
        return False
    subtotal = calculate_total(order)
    auto_percent, auto_discount = calculate_discount(
        subtotal
    )
    after_auto = subtotal - auto_discount
    code, code_percent = get_discount_code()
    code_discount = after_auto * code_percent // 100
    total_discount = auto_discount + code_discount
    final_total = subtotal - total_discount
    line()
    print("PAYMENT SUMMARY")
    line()
    print("SUBTOTAL:", money(subtotal))
    print(
        f"AUTOMATIC DISCOUNT ({auto_percent}%):",
        money(auto_discount)
    )
    print("DISCOUNT CODE:", code)
    print(
        f"CODE DISCOUNT ({code_percent}%):",
        money(code_discount)
    )
    print("TOTAL SAVINGS:", money(total_discount))
    print("FINAL TOTAL:", money(final_total))
    line()
    confirm = get_number(
        "CONFIRM ORDER? (1=YES, 0=NO): ",
        0,
        1
    )
    if confirm == 0:
        print("CHECKOUT CANCELLED.")
        return False
    people = get_number(
        "NUMBER OF PEOPLE TO SPLIT BILL (1-100): ",
        1,
        100
    )
    split_bill(final_total, people)
    line()
    print("FINAL RECEIPT")
    line()
    for i in range(len(order)):
        food = order[i][0]
        price = order[i][1]
        quantity = order[i][2]
        print(f"{i + 1}. {food} x {quantity}")
        print("UNIT PRICE:", money(price))
        print(
            "ITEM TOTAL:",
            money(price * quantity)
        )
        line()
    print("SUBTOTAL:", money(subtotal))
    print(
        f"AUTOMATIC DISCOUNT ({auto_percent}%):",
        money(auto_discount)
    )
    print("DISCOUNT CODE:", code)
    print(
        f"CODE DISCOUNT ({code_percent}%):",
        money(code_discount)
    )
    print("TOTAL SAVINGS:", money(total_discount))
    print("FINAL AMOUNT:", money(final_total))
    print("ORDER STATUS: CONFIRMED")
    split_bill(final_total, people)
    print("ORDER CONFIRMED. THANK YOU!")
    draw_tarot_card()
    return True