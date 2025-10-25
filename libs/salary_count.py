def total_salary(path):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        total = 0
        count = 0

        for line in lines:
            line = line.strip()
            if not line:
                continue  # пропускаємо порожні рядки

            try:
                name, salary = line.split(',')
                total += int(salary)
                count += 1
            except ValueError:
                print(f"Помилка у рядку: '{line}' — пропущено")
                continue

        if count == 0:
            return 0, 0

        average = total / count
        return total, average

    except FileNotFoundError:
        print(f"Файл '{path}' не знайдено.")
        return 0, 0
