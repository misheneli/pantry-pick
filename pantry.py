"""Подбор блюд по продуктам, которые есть дома."""

# В каждом рецепте: название, продукты и короткая инструкция.
RECIPES = [
    ("Омлет", {"яйца", "молоко", "масло"},
     "Взбей яйца с молоком. Вылей на смазанную сковороду и готовь до схватывания."),
    ("Тост с сыром", {"хлеб", "сыр"},
     "Положи сыр на хлеб. Прогрей на сухой сковороде под крышкой, пока сыр не расплавится."),
    ("Овсянка с бананом", {"овсянка", "молоко", "банан"},
     "Свари хлопья на молоке по инструкции на упаковке. Добавь нарезанный банан."),
    ("Салат из огурцов и помидоров", {"огурцы", "помидоры", "масло"},
     "Нарежь овощи, смешай и заправь маслом."),
    ("Картофельное пюре", {"картофель", "молоко", "масло"},
     "Отвари очищенный картофель до мягкости, слей воду и разомни с молоком и маслом."),
    ("Макароны с сыром", {"макароны", "сыр"},
     "Свари макароны по инструкции, слей воду и перемешай с тёртым сыром."),
]


def parse_products(line):
    """Пробелы, регистр и повторяющиеся продукты не влияют на ответ."""
    return {word.strip().lower().replace("ё", "е")
            for word in line.split(",") if word.strip()}


def suggest(products):
    ready = []
    almost = []
    for name, ingredients, instruction in RECIPES:
        missing = ingredients - products
        if not missing:
            ready.append((name, instruction))
        elif len(missing) == 1:
            almost.append((name, next(iter(missing))))
    return ready, almost


def main():
    available = sorted(set().union(*(ingredients for _, ingredients, _ in RECIPES)))
    print("Что приготовить?\nПродукты в рецептах: " + ", ".join(available))
    products = parse_products(input("Что есть дома? Введи продукты через запятую: "))
    if not products:
        print("Список пуст. Попробуй указать хотя бы один продукт.")
        return

    ready, almost = suggest(products)
    print("\nМожно приготовить:")
    for name, instruction in ready:
        print(f"• {name}. {instruction}")
    if not ready:
        print("Пока ни одного блюда.")

    print("\nНе хватает одного продукта:")
    for name, ingredient in almost:
        print(f"• {name} — докупить: {ingredient}")
    if not almost:
        print("Таких рецептов нет.")


if __name__ == "__main__":
    main()
