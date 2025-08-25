# Открываем файл и читаем его
f = open('recipes.txt', 'r', encoding='utf-8')
lines = f.readlines()
f.close()

# Создаем пустой словарь для кулинарной книги
cook_book = {}

# Обрабатываем строки файла
i = 0
while i < len(lines):
    # Пропускаем пустые строки
    if lines[i].strip() == '':
        i += 1
        continue
    
    # Читаем название блюда
    dish_name = lines[i].strip()
    i += 1
    
    # Читаем количество ингредиентов
    ingredients_count = int(lines[i].strip())
    i += 1
    
    # Читаем сами ингредиенты
    ingredients = []
    for j in range(ingredients_count):
        # Разбиваем строку на части по символу |
        parts = lines[i].split('|')
        ingredient = {
            'ingredient_name': parts[0].strip(),
            'quantity': int(parts[1].strip()),
            'measure': parts[2].strip()
        }
        ingredients.append(ingredient)
        i += 1
    
    # Добавляем блюдо в кулинарную книгу
    cook_book[dish_name] = ingredients

# Выводим результат
print("cook_book = {")
for dish, ingredients in cook_book.items():
    print(f"  '{dish}': [")
    for ing in ingredients:
        print(f"    {{'ingredient_name': '{ing['ingredient_name']}', 'quantity': {ing['quantity']}, 'measure': '{ing['measure']}'}},")
    print("  ],")
print("}")