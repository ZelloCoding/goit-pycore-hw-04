from libs.salary_count import total_salary
from libs.cats import get_cats_info


def main():
    # Завдання 1
    total, average = total_salary("assets/salary.txt")
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")

    # Завдання 2
    cats_info = get_cats_info("assets/cats_file.txt")
    print(cats_info)

if __name__ == "__main__":
    main()