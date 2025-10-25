def get_cats_info(path):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        cats_info = []

        for line in lines:
            line = line.strip()
            if not line:
                continue  # пропускаємо порожні рядки

            try:
                cat_id, name, age = line.split(',')

                cats_info.append({'id': cat_id, 'name': name, 'age': age})
            except ValueError:
                print(f"Помилка у рядку: '{line}' — пропущено")
                continue

        return cats_info

    except FileNotFoundError:
        print(f"Файл '{path}' не знайдено.")
        return None
