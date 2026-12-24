









from data import departments
from utils import line, get_number
from orders import browse_menu
from orders import search_menu
from orders import show_order
from orders import edit_order
from orders import clear_order
from checkout import checkout

def select_department():
    line()
    print("SELECT A DEPARTMENT")
    line()
    for i in range(len(departments)):
        print(
            f"{i + 1}. {departments[i][0]}"
        )
    print("0. BACK / EXIT")
    return get_number(
        "COFFEE SHOP OR RESTAURANT? ",
        0,
        len(departments)
    )

def main():
    order = []
    line()
    print("WELCOME TO OUR RESTAURANT AND COFFEE SHOP")
    print("DIGITAL MENU & TAROT EXPERIENCE")
    line()
    department = select_department()
    if department == 0:
        print("GOODBYE!")
        return
    selected_menu = departments[department - 1][1]
    browse_menu(order, selected_menu)
    while True:
        line()
        print(
            "CURRENT DEPARTMENT:",
            departments[department - 1][0]
        )
        print("MAIN MENU")
        line()
        print("1. VIEW MENU AGAIN / ADD ITEMS")
        print("2. SEARCH MENU")
        print("3. VIEW ORDER")
        print("4. EDIT OR REMOVE ITEM")
        print("5. CLEAR ORDER")
        print("6. EXIT")
        print("7. CHANGE DEPARTMENT")
        print("0. CHECKOUT")
        line()
        choice = get_number(
            "CHOOSE AN OPTION: ",
            0,
            7
        )
        if choice == 1:
            browse_menu(order, selected_menu)
        elif choice == 2:
            search_menu(order, selected_menu)
        elif choice == 3:
            show_order(order)
        elif choice == 4:
            edit_order(order)
        elif choice == 5:
            clear_order(order)
        elif choice == 6:
            if len(order) > 0:
                confirm = get_number(
                    "DISCARD ORDER? (1=YES, 0=NO): ",
                    0,
                    1
                )
                if confirm == 0:
                    continue
                order.clear()
            print("GOODBYE!")
            break
        elif choice == 7:
            new_department = select_department()
            if new_department != 0:
                department = new_department
                selected_menu = departments[
                    department - 1
                ][1]
                browse_menu(
                    order,
                    selected_menu
                )
        elif choice == 0:
            completed = checkout(order)
            if completed == True:
                break

if __name__ == "__main__":

    main()