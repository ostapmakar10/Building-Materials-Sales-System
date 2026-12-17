import tabulate

balance = 0

def catalog(data):
    rows = [
        {"name": name, **details}
        for name, details in data.items()
    ]
    print(tabulate.tabulate(rows, tablefmt="fancy_grid"))


def add_product(base_items):
    items_1 = input("Ведіть предмет який ви хочете додати:").strip().capitalize()
    item_category = input("ведіть категорію яку ви хочуте додати:").strip().capitalize()
    item_brand = input("ведіть бренд який ви хочете додати").strip().capitalize()
    item_demention = input("ведіть одницю виміру ").strip().capitalize()
    item_price = float(input("Ведіть ціну продажі").strip())
    item_opt = float(input("Ведіть оптову ціну яку ви хочете додати").strip())
    item_code = input("ведіть арктикул який ви хочете додати").strip().capitalize()

    if items_1 not in base_items:
        base_items[items_1] = {
            "category": item_category,
            "brand": item_brand,
            "unit": item_demention,
            "price": item_price,
            "cost_price": item_opt,
            "location": item_code,
        }


def change_product(base_items):
    name = input("ведіть назву предмета якого ви хочете змінити").capitalize().strip()
    found = False
    for key in list(base_items.keys()):
        if key.lower() == name.lower():
            found = True
            current_key = key
            while True:
                print('''Що ви хочете поміняти
                1.Назву
                2.Категорію
                3.Бренд
                4.Одиниця виміру
                5.Ціну продажу
                6.Собівартість
                7.Код
                0.Вихід''')
                choices = input("ведіть що саме ви xочете поміняти")
                match choices:
                    case '1':
                        new_name = input("ведіть нове імя").capitalize().strip()
                        old_name = current_key

                        if new_name and old_name in base_items:
                            base_items[new_name] = base_items.pop(old_name)
                            current_key = new_name
                    case '2':
                        new_category = input("ведіть нову категорію").capitalize().strip()
                        base_items[current_key]["category"] = new_category
                    case '3':
                        new_brand = input("Ведіть новий бренд").capitalize().strip()
                        base_items[current_key]["brand"] = new_brand
                    case '4':
                        unit_of_measurement = input("Ведіть одиницю виміру").capitalize().strip()
                        base_items[current_key]["unit"] = unit_of_measurement
                    case '5':
                        sell_items = float(input("ведіть ціну продажу").strip())
                        base_items[current_key]["price"] = sell_items
                    case '6':
                        cost = float(input("Ведіть собіварість ").strip())
                        base_items[current_key]["cost_price"] = cost
                    case '7':
                        code = input("Ведіть код ").capitalize().strip()
                        base_items[current_key]["location"] = code

                    case '0':
                        print(" Ви вийшли")
                        break
            break

    if not found:
        print("\033[1;31mError: Товар не знайдено\033[0m")


def delete_item(base_items):
    name = input("ведіть назву предмета якого ви хочете видалити ").capitalize().strip()
    for i in list(base_items.keys()):
        if i.lower() == name.lower():
            del base_items[i]
            return


def search_item(base_items):
    print('''По якому критерію ви хочете знайти
        1.Назва
        2.Категорія
        3.Бренд
        4.Одиниця виміру
        5.Ціну продажі
        6.Собівартість
        7.Код
        ''')
    user_choice = input("Зробіть свій вибір")
    user_choice1 = input("що саме ви хочете вибрати")

    found_items = []
    match user_choice:
        case '1':
            for item in base_items:
                if item.lower() == user_choice1.lower():
                    found_items.append(base_items[item])
        case '2':
            for item in base_items:
                if base_items[item]["category"].lower() == user_choice1.lower():
                    found_items.append(base_items[item])

        case '3':
            for item in base_items:
                if base_items[item]["brand"].lower() == user_choice1.lower():
                    found_items.append(base_items[item])

        case '4':
            for item in base_items:
                if str(base_items[item]["unit"]).lower() == user_choice1.lower():
                    found_items.append(base_items[item])

        case '5':
            for item in base_items:
                if float(base_items[item]["price"]) == float(user_choice1):
                    found_items.append(base_items[item])

        case '6':
            for item in base_items:
                if float(base_items[item]["cost_price"]) == float(user_choice1):
                    found_items.append(base_items[item])

        case '7':
            for item in base_items:
                if base_items[item]["location"].lower() == user_choice1.lower():
                    found_items.append(base_items[item])

    if len(found_items) < 1:
        print("\033[1;31mНе знайдено\033[0m")
        return
    print(tabulate.tabulate(found_items, tablefmt="fancy_grid"))


def balance_update(balance):
    user_balance = float(input("На скільки поповнити баланс: "))

    if user_balance > 0:
        balance += user_balance
        print(f"Баланс поповнено на: {balance} грн")
    else:
        print("Сума має бути більшою за 0.")
    return balance


def pushacare_item(base_items):
    global balance
    user = input("Що ви хочете купити:")
    for i in base_items:
        if i.lower() == user.lower():
            balance -= base_items[i]["price"]
    print(f"ви купили прдмет ваш баланс {balance}")




def undo_item(base_items):
    global balance
    user = input("Що ви хочете повернути:")
    for i in base_items:
        if i.lower() == user.lower():
            balance += base_items[i]["price"]
    print(f"ви повернули баланс ваш баласн тепер {balance}")

