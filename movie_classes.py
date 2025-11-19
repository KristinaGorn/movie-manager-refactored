from abc import ABC, abstractmethod
from typing import List

class Movie(ABC):
    def __init__(self, title: str):
        self.title = title
    
    @abstractmethod
    def matches_condition(self, condition: str) -> bool:
        pass
    
    @abstractmethod
    def __str__(self) -> str:
        pass

class FeatureFilm(Movie):
    def __init__(self, title: str, director: str):
        super().__init__(title)
        self.director = director
    
    def matches_condition(self, condition: str) -> bool:
        if condition.startswith('title='):
            return self.title == condition[6:]
        elif condition.startswith('director='):
            return self.director == condition[9:]
        return False
    
    def __str__(self) -> str:
        return f"Игровой фильм: '{self.title}', режиссер: {self.director}"

class Cartoon(Movie):
    VALID_TYPES = ['рисованный', 'кукольный', 'пластилиновый', 'компьютерный']
    
    def __init__(self, title: str, animation_type: str):
        super().__init__(title)
        if animation_type not in self.VALID_TYPES:
            raise ValueError(f"Неверный тип анимации. Допустимые: {', '.join(self.VALID_TYPES)}")
        self.animation_type = animation_type
    
    def matches_condition(self, condition: str) -> bool:
        if condition.startswith('title='):
            return self.title == condition[6:]
        elif condition.startswith('type='):
            return self.animation_type == condition[5:]
        return False
    
    def __str__(self) -> str:
        return f"Мультфильм: '{self.title}', тип: {self.animation_type}"

class Series(Movie):
    def __init__(self, title: str, director: str, episode_count: int):
        super().__init__(title)
        self.director = director
        self.episode_count = episode_count
    
    def matches_condition(self, condition: str) -> bool:
        if condition.startswith('title='):
            return self.title == condition[6:]
        elif condition.startswith('director='):
            return self.director == condition[9:]
        elif condition.startswith('episodes>'):
            try:
                return self.episode_count > int(condition[9:])
            except ValueError:
                return False
        elif condition.startswith('episodes<'):
            try:
                return self.episode_count < int(condition[9:])
            except ValueError:
                return False
        elif condition.startswith('episodes='):
            try:
                return self.episode_count == int(condition[9:])
            except ValueError:
                return False
        return False
    
    def __str__(self) -> str:
        return f"Сериал: '{self.title}', режиссер: {self.director}, серий: {self.episode_count}"