"""
Модуль констант для системы управления фильмами.

Содержит перечисления для типов фильмов, типов анимации
и операторов условий для фильтрации.
"""

class MovieType:
    """Типы фильмов"""
    FEATURE = "feature"
    CARTOON = "cartoon" 
    SERIES = "series"

class AnimationType:
    """Типы анимации"""
    DRAWN = "рисованный"
    PUPPET = "кукольный"
    CLAYMATION = "пластилиновый"
    COMPUTER = "компьютерный"

class ConditionOperator:
    """Операторы для условий"""
    EQUALS = "="
    GREATER_THAN = ">"
    LESS_THAN = "<"

# Сообщения об ошибках
ERROR_MESSAGES = {
    'invalid_command': "Неизвестная команда: {}",
    'file_not_found': "Файл {} не найден",
    'empty_collection': "Коллекция пуста",
    'movie_added': "Добавлен: {}",
    'movies_removed': "Удалено фильмов: {}"
}