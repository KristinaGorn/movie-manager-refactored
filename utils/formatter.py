"""
Модуль форматирования вывода информации о фильмах.
"""
from typing import List, Optional
from movie_classes import Movie, FeatureFilm, Cartoon, Series


class OutputFormatter:
    """Класс для форматирования вывода информации о фильмах"""

    @staticmethod
    def format_movie_list(movies: List[Movie]) -> str:
        """Форматирует список фильмов для красивого вывода"""
        if not movies:
            return "🎬 Коллекция фильмов пуста"

        lines = []
        lines.append("🎬" + "=" * 58 + "🎬")
        lines.append("                 КОЛЛЕКЦИЯ ФИЛЬМОВ")
        lines.append("🎬" + "=" * 58 + "🎬")

        for i, movie in enumerate(movies, 1):
            emoji = OutputFormatter._get_movie_emoji(movie)
            lines.append(f"{emoji} {i:2d}. {movie}")

        lines.append("🎬" + "=" * 58 + "🎬")
        lines.append(f"📊 Всего фильмов: {len(movies)}")

        stats = OutputFormatter._get_movie_stats(movies)
        if stats:
            lines.append(f"📈 Статистика: {stats}")

        return "\n".join(lines)

    @staticmethod
    def _get_movie_emoji(movie: Movie) -> str:
        """Возвращает эмодзи для типа фильма"""
        if isinstance(movie, FeatureFilm):
            return "🎭"
        if isinstance(movie, Cartoon):
            return "🐰"
        if isinstance(movie, Series):
            return "📺"
        return "🎬"

    @staticmethod
    def _get_movie_stats(movies: List[Movie]) -> str:
        """Собирает статистику по типам фильмов"""
        stats = []
        feature_count = sum(1 for m in movies if isinstance(m, FeatureFilm))
        cartoon_count = sum(1 for m in movies if isinstance(m, Cartoon))
        series_count = sum(1 for m in movies if isinstance(m, Series))

        if feature_count > 0:
            stats.append(f"игровых: {feature_count}")
        if cartoon_count > 0:
            stats.append(f"мультфильмов: {cartoon_count}")
        if series_count > 0:
            stats.append(f"сериалов: {series_count}")

        return ", ".join(stats) if stats else ""

    @staticmethod
    def format_operation_result(
        operation: str, count: Optional[int] = None, movie: Optional[Movie] = None
    ) -> str:
        """Форматирует результат операции"""
        if operation == "add" and movie:
            emoji = OutputFormatter._get_movie_emoji(movie)
            return f"✅ {emoji} Успешно добавлен: {movie}"

        if operation == "remove" and count is not None:
            if count == 0:
                return "ℹ️ Фильмы для удаления не найдены"
            if count == 1:
                return "✅ Удален 1 фильм"
            return f"✅ Удалено фильмов: {count}"

        if operation == "process":
            return "📁 Обработка файла завершена"

        return f"Операция '{operation}' выполнена"

    @staticmethod
    def format_file_processing_header(filename: str) -> str:
        """Форматирует заголовок для обработки файла"""
        return f"\n📂 ОБРАБОТКА ФАЙЛА: {filename}\n" + "=" * 60

    @staticmethod
    def format_command_execution(line_num: int, command: str) -> str:
        """Форматирует информацию о выполнении команды"""
        return f"[Строка {line_num}] 🚀 {command}"
