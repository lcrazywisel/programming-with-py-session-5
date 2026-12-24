









import math
from utils import line, money
from data import discount_codes

def calculate_total(order):
    total = 0
    for i in range(len(order)):
        price = order[i][1]
        quantity = order[i][2]
        total += price * quantity
    return total

def calculate_discount(total):
    if total >= 2000000:
        percent = 10
    elif total >= 1000000:
        percent = 5
    else:
        percent = 0
    discount = total * percent // 100
    return percent, discount

def split_bill(total, people):
    lower_share = total // people
    higher_share = math.ceil(total / people)
    remainder = total % people
    line()
    print("BILL SPLIT")
    line()
    print("NUMBER OF PEOPLE:", people)
    print("TOTAL AMOUNT:", money(total))
    if remainder == 0:
        print(
            f"{people} PERSON(S): "
            f"{money(lower_share)} EACH"
        )
    else:
        print(
            f"{remainder} PERSON(S): "
            f"{money(higher_share)} EACH"
        )
        print(
            f"{people - remainder} PERSON(S): "
            f"{money(lower_share)} EACH"
        )
    line()

def get_discount_code():
    while True:
        code = input(
            "ENTER DISCOUNT CODE (0 TO SKIP): "
        ).strip().upper()
        if code == "0" or code == "":
            return "NONE", 0
        for i in range(len(discount_codes)):
            if code == discount_codes[i][0]:
                percent = discount_codes[i][1]
                print("DISCOUNT CODE ACCEPTED!")
                return code, percent
        print("INVALID DISCOUNT CODE. TRY AGAIN.")