import sys
from pathlib import Path
from colorama import Fore, Style, init

# Ініціалізуємо авторесет для віндовс в colorama
init(autoreset=True)

def print_directory_structure(path: Path, indent: int = 0):
    """Рекурсивно виводить структуру директорії з кольоровим форматуванням."""
    try:
        for item in path.iterdir():
            if item.is_dir():
                print(" " * indent + f"{Fore.BLUE}{item.name}/")
                print_directory_structure(item, indent + 4)
            else:
                print(" " * indent + f"{Fore.GREEN}{item.name}")
    except PermissionError:
        print(" " * indent + f"{Fore.RED}[Access denied]")


def main():
    # Перевірка аргументів командного рядка
    if len(sys.argv) < 2:
        print(f"{Fore.RED}Error: need at least 1 argument with correct path to directory.")
        print(f"Example: python hw03.py /path/to/directory")
        sys.exit(1)

    directory_path = Path(sys.argv[1])

    # Перевірка чи шлях існує
    if not directory_path.exists():
        print(f"{Fore.RED}Error: path '{directory_path}' doesn't exist.")
        sys.exit(1)

    # Перевірка чи це директорія
    if not directory_path.is_dir():
        print(f"{Fore.RED}Error: '{directory_path}' not a directory.")
        sys.exit(1)

    # Вивід структури
    print(f"{Fore.CYAN}Directory structure: {directory_path}")
    print_directory_structure(directory_path)


if __name__ == "__main__":
    main()