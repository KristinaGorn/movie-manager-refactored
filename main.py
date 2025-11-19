from movie_manager import MovieManager
import sys
import os

def main():
    """Основная функция для обработки файлов с командами"""
    manager = MovieManager()
    
    if len(sys.argv) > 1:
        # Если указан файл в аргументах командной строки
        filename = sys.argv[1]
        manager.process_commands_from_file(filename)
    else:
        # Если файл не указан, используем тестовые файлы
        test_files = ['test_commands.txt', 'test_animation.txt']
        
        for test_file in test_files:
            if os.path.exists(test_file):
                print(f"\n{'='*60}")
                print(f"ОБРАБОТКА ФАЙЛА: {test_file}")
                print(f"{'='*60}")
                manager.process_commands_from_file(test_file)
            else:
                print(f"Файл {test_file} не найден, создаем пример...")
                create_example_file(test_file)
                
        # Если нет тестовых файлов, создаем пример и работаем с ним
        if not any(os.path.exists(f) for f in test_files):
            example_file = "example_commands.txt"
            create_example_file(example_file)
            manager.process_commands_from_file(example_file)

def create_example_file(filename: str):
    """Создает пример файла с командами"""
    if filename == "test_commands.txt":
        content = """# Тестовый файл с командами для системы управления фильмами
# Форматы команд:
# ADD feature:название:режиссер
# ADD cartoon:название:тип_анимации
# ADD series:название:режиссер:количество_серий
# REM условие
# PRINT

ADD feature:Побег из Шоушенка:Фрэнк Дарабонт
ADD feature:Список Шиндлера:Стивен Спилберг
ADD cartoon:Ежик в тумане:кукольный
ADD series:Во все тяжкие:Винс Гиллиган:62
PRINT
REM director=Фрэнк Дарабонт
PRINT
REM type=кукольный
PRINT
"""
    elif filename == "test_animation.txt":
        content = """# Тест разных типов анимации
ADD cartoon:Том и Джерри:рисованный
ADD cartoon:Уоллес и Громит:пластилиновый
ADD cartoon:Холодное сердце:компьютерный
ADD cartoon:Снежная королева:кукольный
PRINT
REM type=компьютерный
PRINT
"""
    else:
        content = """# Пример файла с командами
ADD feature:Интерстеллар:Кристофер Нолан
ADD cartoon:Тайна Коко:компьютерный
ADD series:Игра престолов:Дэвид Бениофф:73
PRINT
ADD feature:Начало:Кристофер Нолан
PRINT
REM director=Кристофер Нолан
PRINT
ADD series:Друзья:Дэвид Крейн:236
REM episodes>100
PRINT
"""
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Создан пример файла: {filename}")

if __name__ == "__main__":
    main()