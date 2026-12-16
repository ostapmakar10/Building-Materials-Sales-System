from random import choice

import tabulate

def catalog(data):

    print(tabulate.tabulate(data,tablefmt="fancy_grid"))

def add_product(base_items):
    items_1=input("Ведіть предмет який ви хочете додати:").capitalize().strip()
    item_category = input("ведіть категорію яку ви хочуте додати:").capitalize().strip()
    item_brand= input("ведіть бренд який ви хочете додати").capitalize().strip()
    item_demention = input("ведіть одницю виміру ").capitalize().strip()
    item_price = float(input("Ведіть ціну продажі").capitalize().strip())
    item_opt = input("Ведіть оптову ціну яку ви хочете додати").capitalize().strip()
    item_code=input("ведіть арктикул який ви хочете додати").capitalize().strip()
    if items_1 not in base_items:

        base_items.append((items_1,item_category,item_brand,item_demention,item_price,item_opt,item_code))



def change_product(base_items):
    name=input("ведіть назву предмета якого ви хочете змінити").capitalize().strip()
    for i in range(len(base_items)):
        if base_items[i][0].lower() == name.lower():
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
                choices=input("ведіть що саме ви xочете поміняти")
                match choices:
                    case '1':
                        new_name=input("ведіть нове імя").capitalize().strip()
                        temp = list(base_items[i])
                        temp[0] = new_name
                        base_items[i]=temp
                    case '2':
                        new_category=input("ведіть нову категорію").capitalize().strip()
                        temp= list(base_items[i])
                        temp[1] = new_category
                        base_items[i]=temp
                    case '3':
                        new_brand=input("Ведіть новий бренд").capitalize().strip()
                        temp=list(base_items[i])
                        temp[2] = new_brand
                        base_items[i]=temp
                    case '4':
                        unit_of_measurement=input("Ведіть одиницю виміру").capitalize().strip()
                        temp = list(base_items[i])
                        temp[3] = unit_of_measurement
                        base_items[i]=temp
                    case '5':
                        sell_items=input("ведіть ціну продажу").capitalize().strip()
                        temp = list(base_items[i])
                        temp[4] = sell_items
                        base_items[i]=temp
                    case '6':
                        cost=input("Ведіть собіварість ").capitalize().strip()
                        temp = list(base_items[i])
                        temp[5] = cost
                        base_items[i]=temp
                    case '7':
                        code=input("Ведіть код ").capitalize().strip()
                        temp = list(base_items[i])
                        temp[6] = code
                        base_items[i]=temp

                    case '0':
                        print(" Ви вийшли")
                        break
        break

    print("\033[1;31mError: Товар не знайдено\033[0m")












