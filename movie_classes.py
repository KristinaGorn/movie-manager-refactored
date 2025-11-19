"""
Модуль классов фильмов.
"""
from abc import ABC, abstractmethod


class Movie(ABC):
    """Абстрактный базовый класс для всех фильмов"""

    def __init__(self, title: str):
        self.title = title

    @abstractmethod
    def matches_condition(self, condition: str) -> bool:
        """Проверяет, удовлетворяет ли фильм условию"""

    @abstractmethod
    def __str__(self) -> str:
        """Строковое представление фильма"""


class FeatureFilm(Movie):
    """Класс для игровых фильмов"""

    def __init__(self, title: str, director: str):
        super().__init__(title)
        self.director = director

    def matches_condition(self, condition: str) -> bool:
        """Проверяет условие для игрового фильма"""
        if "=" in condition:
            field, value = condition.split("=", 1)
            if field == "title":
                return self.title == value
            if field == "director":
                return self.director == value
        return False

    def __str__(self) -> str:
        return f"Игровой фильм: '{self.title}', режиссер: {self.director}"


class Cartoon(Movie):
    """Класс для мультфильмов"""

    VALID_TYPES = ["рисованный", "кукольный", "пластилиновый", "компьютерный"]

    def __init__(self, title: str, animation_type: str):
        super().__init__(title)
        if animation_type not in self.VALID_TYPES:
            valid_types_str = ", ".join(self.VALID_TYPES)
            raise ValueError(f"Неверный тип анимации. Допустимые: {valid_types_str}")
        self.animation_type = animation_type

    def matches_condition(self, condition: str) -> bool:
        """Проверяет условие для мультфильма"""
        if "=" in condition:
            field, value = condition.split("=", 1)
            if field == "title":
                return self.title == value
            if field == "type":
                return self.animation_type == value
        return False

    def __str__(self) -> str:
        return f"Мультфильм: '{self.title}', тип: {self.animation_type}"


class Series(Movie):
    """Класс для сериалов"""

    def __init__(self, title: str, director: str, episode_count: int):
        super().__init__(title)
        self.director = director
        self.episode_count = episode_count

    def matches_condition(self, condition: str) -> bool:
        """Проверяет условие для сериала"""
        # Объединяем логику для уменьшения return statements
        result = False

        if "=" in condition:
            field, value = condition.split("=", 1)
            if field == "title":
                result = self.title == value
            elif field == "director":
                result = self.director == value
            elif field == "episodes":
                try:
                    result = self.episode_count == int(value)
                except ValueError:
                    result = False

        elif ">" in condition:
            field, value = condition.split(">", 1)
            if field == "episodes":
                try:
                    result = self.episode_count > int(value)
                except ValueError:
                    result = False

        elif "<" in condition:
            field, value = condition.split("<", 1)
            if field == "episodes":
                try:
                    result = self.episode_count < int(value)
                except ValueError:
                    result = False

        return result

    def __str__(self) -> str:
        return f"Сериал: '{self.title}', режиссер: {self.director}, серий: {self.episode_count}"
