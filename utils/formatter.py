"""Модуль для форматирования вывода информации о фильмах"""
from typing import List
from movie_classes import Movie
from utils.constants import AnimationType


class OutputFormatter:
    """Класс для форматирования вывода информации о фильмах"""
    
    @staticmethod
    def format_movie_list(movies: List[Movie]) -> str:
        """
        Форматирует список фильмов для красивого вывода
        
        Args:
            movies: Список объектов Movie
            
        Returns:
            Отформатированная строка с информацией о фильмах
        """
        if not movies:
            return "🎬 Коллекция фильмов пуста"
        
        lines = []
        lines.append("🎬" + "="*58 + "🎬")
        lines.append("                 КОЛЛЕКЦИЯ ФИЛЬМОВ")
        lines.append("🎬" + "="*58 + "🎬")
        
        for i, movie in enumerate(movies, 1):
            # Добавляем эмодзи в зависимости от типа фильма
            emoji = OutputFormatter._get_movie_emoji(movie)
            lines.append(f"{emoji} {i:2d}. {movie}")
        
        lines.append("🎬" + "="*58 + "🎬")
        lines.append(f"📊 Всего фильмов: {len(movies)}")
        
        # Добавляем статистику по типам фильмов
        stats = OutputFormatter._get_movie_stats(movies)
        if stats:
            lines.append(f"📈 Статистика: {stats}")
        
        return "\n".join(lines)
    
    @staticmethod
    def _get_movie_emoji(movie) -> str:
        """Возвращает эмодзи для типа фильма"""
        from movie_classes import FeatureFilm, Cartoon, Series
        
        if isinstance(movie, FeatureFilm):
            return "🎭"  # Игровой фильм
        elif isinstance(movie, Cartoon):
            return "🐰"  # Мультфильм
        elif isinstance(movie, Series):
            return "📺"  # Сериал
        else:
            return "🎬"  # По умолчанию
    
    @staticmethod
    def _get_movie_stats(movies: List[Movie]) -> str:
        """Собирает статистику по типам фильмов"""
        from movie_classes import FeatureFilm, Cartoon, Series
        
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
    def format_operation_result(operation: str, count: int = None, movie=None) -> str:
        """
        Форматирует результат операции
        
        Args:
            operation: Тип операции ('add', 'remove', 'process')
            count: Количество затронутых фильмов (для удаления)
            movie: Объект фильма (для добавления)
        """
        if operation == 'add' and movie:
            emoji = OutputFormatter._get_movie_emoji(movie)
            return f"✅ {emoji} Успешно добавлен: {movie}"
        
        elif operation == 'remove' and count is not None:
            if count == 0:
                return "ℹ️  Фильмы для удаления не найдены"
            elif count == 1:
                return f"✅ Удален 1 фильм"
            else:
                return f"✅ Удалено фильмов: {count}"
        
        elif operation == 'process':
            return f"📁 Обработка файла завершена"
        
        else:
            return f"Операция '{operation}' выполнена"
    
    @staticmethod
    def format_file_processing_header(filename: str) -> str:
        """Форматирует заголовок для обработки файла"""
        return f"\n📂 ОБРАБОТКА ФАЙЛА: {filename}\n" + "="*60
    
    @staticmethod
    def format_command_execution(line_num: int, command: str) -> str:
        """Форматирует информацию о выполнении команды"""
        return f"[Строка {line_num}] 🚀 {command}"*
    