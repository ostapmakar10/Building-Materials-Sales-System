import tabulate
from data.sklad import base_items
from logic.operation import*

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
        print("  6. Оформити продаж / замовлення")
        print("  7. Оформити повернення товару")
        print("  8. Управління клієнтами (додати / переглянути)")
        print("  9. Переглянути історію замовлень")
        print("\n [АНАЛІТИКА]")
        print("----------------------------------------------")
        print("  0. Вихід з програми")
        print("==============================================")
        user=input("зробіть свій вибір")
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









if __name__ == '__main__':
    menu()
