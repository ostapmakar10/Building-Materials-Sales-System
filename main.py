import tabulate
from data.sklad import base_items
from logic.operation import *


def menu():
    while True:
        print("\n==============================================")
        print("   СИСТЕМА ПРОДАЖУ БУДІВЕЛЬНИХ МАТЕРІАЛІВ")
        print("==============================================")
        print(" [СКЛАД ТА ТОВАРИ]")
        print("  1. Переглянути залишки на складі")
        print("  2. Додати новий товар")
        print("  3. Редагувати інформацію про товар")
        print("  4. Видалити товар")
        print("  5. Пошук товарів за параметрами")
        print("\n [ПРОДАЖІ ТА КЛІЄНТИ]")
        print("  6. Поповнити баланс")
        print("  7. Оформити  замовлення")
        print("  8. Оформити повернення товару")
        print("  9. Управління клієнтами (додати / переглянути)")
        print("  10. Переглянути історію замовлень")
        print("\n [АНАЛІТИКА]")
        print("----------------------------------------------")
        print("  0. Вихід з програми")
        print("==============================================")
        user = input("зробіть свій вибір").strip()
        match user:
            case '1':
                catalog(base_items)
            case '2':
                add_product(base_items)
            case '3':
                change_product(base_items)
            case '4':
                delete_item(base_items)
            case '5':
                search_item(base_items)
            case '6':
                balance_update(balance)
                pass
            case '7':
                pushacare_item(base_items)
            case '8':
                undo_item(base_items)

            case '0':
                break


if __name__ == '__main__':
    menu()