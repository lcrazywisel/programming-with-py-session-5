









import math
import random

menu = [
    ["CHINESE FOOD", [
        ["Kung Pao Chicken", 450000],
        ["Sweet & Sour Chicken", 420000],
        ["Chow Mein", 350000],
        ["Fried Rice", 300000],
        ["Mapo Tofu", 320000],
        ["Peking Duck", 850000],
        ["Spring Rolls", 250000],
        ["Beef & Broccoli", 480000],
        ["Wonton Soup", 280000],
        ["Dan Dan Noodles", 370000],
    ]],
    ["ITALIAN FOOD", [
        ["Margherita Pizza", 390000],
        ["Pepperoni Pizza", 450000],
        ["Spaghetti Carbonara", 410000],
        ["Lasagna", 430000],
        ["Fettuccine Alfredo", 420000],
        ["Risotto", 400000],
        ["Ravioli", 380000],
        ["Gnocchi", 350000],
        ["Penne Arrabbiata", 360000],
        ["Chicken Parmigiana", 470000],
    ]],
    ["IRANIAN FOOD", [
        ["Kabab Koobide", 390000],
        ["Joojeh Kabab", 370000],
        ["Kabab Barg", 650000],
        ["Ghormeh Sabzi", 320000],
        ["Gheimeh", 310000],
        ["Zereshk Polo", 390000],
        ["Baghali Polo", 520000],
        ["Fesenjan", 440000],
        ["Tahchin", 350000],
        ["Dizi", 380000],
    ]],
    ["APPETIZERS", [
        ["Caesar Salad", 260000],
        ["Greek Salad", 230000],
        ["Garlic Bread", 150000],
        ["Mozzarella Sticks", 220000],
        ["French Fries", 160000],
        ["Onion Rings", 170000],
        ["Chicken Wings", 290000],
        ["Bruschetta", 190000],
        ["Mushroom Soup", 180000],
        ["Hummus", 160000],
    ]],
    ["DRINKS", [
        ["Coca-Cola", 65000],
        ["Sprite", 65000],
        ["Mineral Water", 30000],
        ["Lemonade", 110000],
        ["Virgin Mojito", 140000],
        ["Orange Juice", 130000],
        ["Iced Tea", 95000],
        ["Chocolate Milkshake", 180000],
        ["Strawberry Smoothie", 170000],
        ["Espresso", 90000],
    ]],
]

# Complimentary tarot card messages for entertainment and reflection
tarot_cards = [
    ['The Fool', 'New beginnings and curiosity.', 'Take a small step toward something unfamiliar, while staying mindful of the risks.'],
    ['The Magician', 'Creativity and initiative.', 'Use the skills and resources you already have to turn an idea into action.'],
    ['The High Priestess', 'Intuition and reflection.', 'Make room for quiet thought before reaching a decision.'],
    ['The Empress', 'Nurturing and abundance.', 'Give attention to the people, projects and pleasures that help you grow.'],
    ['The Emperor', 'Structure and stability.', 'Set clear boundaries and build a steady foundation for your goals.'],
    ['The Hierophant', 'Tradition and learning.', 'Consider what trusted wisdom can teach you, and decide what fits your values.'],
    ['The Lovers', 'Connection and choice.', 'Let honesty and shared values guide your relationships and decisions.'],
    ['The Chariot', 'Determination and direction.', 'Choose a clear goal and focus your energy on the next practical step.'],
    ['Strength', 'Courage and patience.', 'Meet challenges with compassion rather than force.'],
    ['The Hermit', 'Solitude and self-discovery.', 'Take time away from distractions to consider what matters to you.'],
    ['Wheel of Fortune', 'Change and cycles.', 'Stay flexible when circumstances shift; not everything is within your control.'],
    ['Justice', 'Fairness and accountability.', 'Weigh your options carefully and take responsibility for your choices.'],
    ['The Hanged Man', 'Pause and perspective.', 'Try looking at a familiar problem from a different angle.'],
    ['Death', 'Transformation and renewal.', 'Consider letting go of a habit or chapter that no longer serves you.'],
    ['Temperance', 'Balance and harmony.', 'Seek a sustainable pace and allow different parts of your life to coexist.'],
    ['The Devil', 'Attachment and awareness.', 'Reflect on patterns that limit your freedom and consider healthier alternatives.'],
    ['The Tower', 'Disruption and rebuilding.', 'When plans change, consider what can be learned and rebuilt more thoughtfully.'],
    ['The Star', 'Hope and inspiration.', 'Reconnect with something that encourages you and gives you a sense of possibility.'],
    ['The Moon', 'Uncertainty and imagination.', 'Give yourself time to separate assumptions from what you actually know.'],
    ['The Sun', 'Joy and clarity.', 'Notice the simple things that bring warmth and confidence to your day.'],
    ['Judgement', 'Reflection and renewal.', 'Review your past choices with kindness and consider what you want to do differently.'],
    ['The World', 'Completion and fulfillment.', 'Celebrate the progress you have made before moving on to your next goal.'],
]


# Display and input helpers
def line():
    print("-" * 52)


def money(amount):
    return f"{amount:,} TOMANS"


def get_number(message, minimum, maximum):

    while True:

        value = input(message).strip()

        if value.isdecimal() and len(value) <= 10:

            number = int(value)

            if minimum <= number <= maximum:

                return number

        print(f"PLEASE ENTER A NUMBER FROM {minimum} TO {maximum}.")


# Order calculations
def calculate_total(order):
    total = 0
    for i in range(len(order)):
        total += order[i][1] * order[i][2]
    return total


def calculate_discount(total):
    # Example discount policy
    if total >= 2000000:
        percent = 10
    elif total >= 1000000:
        percent = 5
    else:
        percent = 0
    discount = total * percent // 100
    return percent, discount


def add_item(order, food, price, quantity):
    for i in range(len(order)):
        if order[i][0] == food:
            order[i][2] += quantity
            return
    order.append([food, price, quantity])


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


def browse_menu(order):
    line()
    print("FOOD CATEGORIES")
    for i in range(len(menu)):
        print(f"{i + 1}. {menu[i][0]}")
    print("0. BACK")

    category = get_number("CHOOSE A CATEGORY: ", 0, len(menu))
    if category != 0:
        print(menu[category - 1][0])
        select_item(menu[category - 1][1], order)


def search_menu(order):
    keyword = input("SEARCH FOR A FOOD OR DRINK: ").strip().lower()
    if keyword == "":
        print("ENTER A SEARCH KEYWORD.")
        return

    results = []
    for i in range(len(menu)):
        for j in range(len(menu[i][1])):
            item = menu[i][1][j]
            if keyword in item[0].lower() or keyword in menu[i][0].lower():
                results.append(item)

    select_item(results, order)


def show_order(order):
    line()
    print("YOUR ORDER")
    if len(order) == 0:
        print("NO ITEMS ORDERED!")
        return False

    count = 0
    for i in range(len(order)):
        food, price, quantity = order[i]
        print(f"{i + 1}. {food} x {quantity}")
        print(f"   {money(price)} EACH | {money(price * quantity)}")
        count += quantity

    line()
    print("TOTAL ITEMS:", count)
    print("SUBTOTAL:", money(calculate_total(order)))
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


# Split the final amount using math.ceil, without overcharging
def split_bill(total, people):
    lower_share = total // people
    higher_share = math.ceil(total / people)
    remainder = total % people

    line()
    print("BILL SPLIT")
    if remainder == 0:
        print(f"{people} PERSON(S): {money(lower_share)} EACH")
    else:
        print(f"{remainder} PERSON(S): {money(higher_share)} EACH")
        print(f"{people - remainder} PERSON(S): {money(lower_share)} EACH")


def draw_tarot_card():
    card = random.choice(tarot_cards)

    line()
    print("YOUR COMPLIMENTARY TAROT CARD")
    line()
    print("CARD:", card[0])
    print("MEANING:", card[1])
    print("MESSAGE:", card[2])
    print("For entertainment and personal reflection only.")
    line()


def checkout(order):
    if not show_order(order):
        return False

    subtotal = calculate_total(order)
    percent, discount = calculate_discount(subtotal)
    final_total = subtotal - discount

    line()
    print("PAYMENT SUMMARY")
    print("SUBTOTAL:", money(subtotal))
    print(f"DISCOUNT ({percent}%):", money(discount))
    print("FINAL TOTAL:", money(final_total))

    confirm = get_number("CONFIRM ORDER? (1=YES, 0=NO): ", 0, 1)
    if confirm == 0:
        print("CHECKOUT CANCELLED.")
        return False

    people = get_number("NUMBER OF PEOPLE TO SPLIT BILL (1-100): ", 1, 100)
    split_bill(final_total, people)

    line()
    print("FINAL RECEIPT")
    show_order(order)
    print(f"DISCOUNT ({percent}%):", money(discount))
    print("FINAL AMOUNT:", money(final_total))
    line()
    print("ORDER CONFIRMED. THANK YOU!")
    draw_tarot_card()
    return True

def main():
    order = []
    print("WELCOME TO OUR DIGITAL MENU")

    while True:
        line()
        print("1. VIEW FOOD MENU")
        print("2. SEARCH MENU")
        print("3. VIEW ORDER")
        print("4. EDIT OR REMOVE ITEM")
        print("5. CLEAR ORDER")
        print("0. CHECKOUT")
        print("6. EXIT")

        choice = get_number("CHOOSE AN OPTION: ", 0, 6)

        if choice == 1:
            browse_menu(order)
        elif choice == 2:
            search_menu(order)
        elif choice == 3:
            show_order(order)
        elif choice == 4:
            edit_order(order)
        elif choice == 5:
            clear_order(order)
        elif choice == 0:
            if checkout(order):
                break
        elif choice == 6:
            if len(order) > 0:
                confirm = get_number("DISCARD ORDER? (1=YES, 0=NO): ", 0, 1)
                if confirm == 0:
                    continue
            print("GOODBYE!")
            break


if __name__ == "__main__":
    main()
