"""
Модуль фабрики для создания объектов фильмов.

Содержит класс MovieFactory для создания объектов
FeatureFilm, Cartoon, Series из строковых данных.
"""
from typing import List
from movie_classes import Movie, FeatureFilm, Cartoon, Series
from utils.constants import MovieType


class MovieFactory:
    """Фабрика для создания объектов фильмов"""
    
    @staticmethod
    def create_movie(data: str) -> Movie:
        """
        Создает объект фильма из строки данных
        
        Args:
            data: Строка в формате "тип:название:параметры"
            
        Returns:
            Объект Movie
            
        Raises:
            ValueError: При неверном формате данных
        """
        parts = data.split(':')
        if len(parts) < 2:
            raise ValueError("Неверный формат данных. Используйте: тип:название:параметры")
        
        movie_type = parts[0].lower()
        title = parts[1]
        
        if movie_type == MovieType.FEATURE:
            return MovieFactory._create_feature(title, parts)
        elif movie_type == MovieType.CARTOON:
            return MovieFactory._create_cartoon(title, parts)
        elif movie_type == MovieType.SERIES:
            return MovieFactory._create_series(title, parts)
        else:
            raise ValueError(f"Неизвестный тип фильма: {movie_type}")
    
    @staticmethod
    def _create_feature(title: str, parts: List[str]) -> FeatureFilm:
        """Создает игровой фильм"""
        if len(parts) < 3:
            raise ValueError("Для игрового фильма укажите: feature:название:режиссер")
        return FeatureFilm(title, parts[2])
    
    @staticmethod
    def _create_cartoon(title: str, parts: List[str]) -> Cartoon:
        """Создает мультфильм"""
        if len(parts) < 3:
            raise ValueError("Для мультфильма укажите: cartoon:название:тип_анимации")
        return Cartoon(title, parts[2])
    
    @staticmethod
    def _create_series(title: str, parts: List[str]) -> Series:
        """Создает сериал"""
        if len(parts) < 4:
            raise ValueError("Для сериала укажите: series:название:режиссер:количество_серий")
        try:
            episodes = int(parts[3])
            return Series(title, parts[2], episodes)
        except ValueError:
            raise ValueError("Количество серий должно быть числом")