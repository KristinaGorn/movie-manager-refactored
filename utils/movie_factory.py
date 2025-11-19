"""
Модуль фабрики для создания объектов фильмов.
"""
from typing import List
from movie_classes import FeatureFilm, Cartoon, Series
from utils.constants import MovieType


class MovieFactory:
    """Фабрика для создания объектов фильмов"""

    @staticmethod
    def create_movie(data: str) -> FeatureFilm | Cartoon | Series:
        """Создает объект фильма из строки данных"""
        parts = data.split(":")
        if len(parts) < 2:
            raise ValueError("Неверный формат данных")

        movie_type = parts[0].lower()
        title = parts[1]

        if movie_type == MovieType.FEATURE:
            return MovieFactory._create_feature(title, parts)
        if movie_type == MovieType.CARTOON:
            return MovieFactory._create_cartoon(title, parts)
        if movie_type == MovieType.SERIES:
            return MovieFactory._create_series(title, parts)
        raise ValueError(f"Неизвестный тип фильма: {movie_type}")

    @staticmethod
    def _create_feature(title: str, parts: List[str]) -> FeatureFilm:
        """Создает игровой фильм"""
        if len(parts) < 3:
            raise ValueError("Для игрового фильма укажите режиссера")
        return FeatureFilm(title, parts[2])

    @staticmethod
    def _create_cartoon(title: str, parts: List[str]) -> Cartoon:
        """Создает мультфильм"""
        if len(parts) < 3:
            raise ValueError("Для мультфильма укажите тип анимации")
        return Cartoon(title, parts[2])

    @staticmethod
    def _create_series(title: str, parts: List[str]) -> Series:
        """Создает сериал"""
        if len(parts) < 4:
            raise ValueError("Для сериала укажите режиссера и количество серий")
        try:
            episodes = int(parts[3])
            return Series(title, parts[2], episodes)
        except ValueError as exc:
            raise ValueError("Количество серий должно быть числом") from exc
