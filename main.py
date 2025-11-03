# Завдання 1
# a = int(input("Введіть перше число: "))
# b = int(input("Введіть друге число: "))
#
# start = min(a, b)
# end = max(a, b)
#
# suma = sum(range(start + 1, end))
# print("Сума чисел між ними:", suma)

# Завдання 2
# suma = sum(i for i in range(1, 101) if i % 2 == 0)
# print("Сума парних чисел від 1 до 100:", suma)

# Завдання 3
# text = input("Введіть рядок: ")
#
# for ch in text:
#     print(ch)

# Завдання 4
# numbers = [int(x) for x in input("Введіть числа через пробіл: ").split()]
# even_numbers = [n for n in numbers if n % 2 == 0]
#
# print("Парні числа:", even_numbers)

# Завдання 5
# def capitalized_strings(strings):
#     return [s for s in strings if s and s[0].isupper()]
#
# words = input("Введіть кілька слів через пробіл: ").split()
# result = capitalized_strings(words)
# print("Рядки з великої літери:", result)



# Завдання 6
# def contains_python(strings):
#     return [s for s in strings if "Python" in s]
#
# phrases = input("Введіть рядки через крапку з комою: ").split(";")
# result = contains_python(phrases)
# print("Рядки, що містять 'Python':", result)

# Завдання ООП
class WebPage:
    def __init__(self, title, content):
        self.title = title
        self.content = content

    def display_info(self):
        print(f"\n--- Сторінка ---")
        print(f"Заголовок: {self.title}")
        print(f"Вміст: {self.content}")


class WebSite:
    def __init__(self, name, url):
        self.name = name
        self.url = url
        self.pages = []

    def add_page(self, page):
        self.pages.append(page)
        print(f"Сторінку '{page.title}' додано до сайту.")

    def remove_page(self, title):
        for page in self.pages:
            if page.title == title:
                self.pages.remove(page)
                print(f"Сторінку '{title}' видалено.")
                return
        print(f"Сторінку '{title}' не знайдено.")

    def display_info(self):
        print(f"\n=== Інформація про сайт ===")
        print(f"Назва: {self.name}")
        print(f"URL: {self.url}")
        print(f"Кількість сторінок: {len(self.pages)}")

        if self.pages:
            print("\nСписок сторінок:")
            for page in self.pages:
                print(f"- {page.title}")
        else:
            print("Немає сторінок на сайті.")


def main():
    site = None

    while True:
        print("\n=== МЕНЮ ===")
        print("1. Створити новий сайт")
        print("2. Додати сторінку")
        print("3. Видалити сторінку")
        print("4. Переглянути інформацію про сайт")
        print("5. Переглянути сторінки")
        print("0. Вихід")

        choice = input("Оберіть дію: ")

        if choice == "1":
            name = input("Введіть назву сайту: ")
            url = input("Введіть URL сайту: ")
            site = WebSite(name, url)
            print("Сайт створено!")

        elif choice == "2":
            if not site:
                print("Спочатку створіть сайт.")
                continue
            title = input("Введіть заголовок сторінки: ")
            content = input("Введіть вміст сторінки: ")
            page = WebPage(title, content)
            site.add_page(page)

        elif choice == "3":
            if not site:
                print("Спочатку створіть сайт.")
                continue
            title = input("Введіть заголовок сторінки для видалення: ")
            site.remove_page(title)

        elif choice == "4":
            if not site:
                print("Спочатку створіть сайт.")
                continue
            site.display_info()

        elif choice == "5":
            if not site or not site.pages:
                print("Немає сторінок для відображення.")
                continue
            for page in site.pages:
                page.display_info()

        elif choice == "0":
            print("Вихід із програми.")
            break

        else:
            print("Невірний вибір. Спробуйте ще раз.")


if __name__ == "__main__":
    main()
