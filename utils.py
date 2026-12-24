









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
        print(
            f"PLEASE ENTER A NUMBER "
            f"FROM {minimum} TO {maximum}."
        )