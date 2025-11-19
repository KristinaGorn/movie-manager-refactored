from typing import List
from movie_classes import Movie, FeatureFilm, Cartoon, Series

class MovieManager:
    def __init__(self):
        self.movies: List[Movie] = []
    
    def add_movie(self, data: str) -> None:
        """Добавляет фильм в коллекцию"""
        try:
            movie = self._parse_movie_data(data)
            if movie:
                self.movies.append(movie)
                print(f"Добавлен: {movie}")
        except Exception as e:
            print(f"Ошибка при добавлении фильма: {e}")
    
    def remove_movies(self, condition: str) -> None:
        """Удаляет фильмы по условию"""
        initial_count = len(self.movies)
        self.movies = [movie for movie in self.movies if not movie.matches_condition(condition)]
        removed_count = initial_count - len(self.movies)
        print(f"Удалено фильмов: {removed_count}")
    
    def print_movies(self) -> None:
        """Выводит все фильмы в коллекции"""
        if not self.movies:
            print("Коллекция пуста")
            return
        
        print("\n" + "="*50)
        print("КОЛЛЕКЦИЯ ФИЛЬМОВ")
        print("="*50)
        for i, movie in enumerate(self.movies, 1):
            print(f"{i}. {movie}")
        print("="*50)
    
    def _parse_movie_data(self, data: str) -> Movie:
        """
        Парсит строку с данными фильма
        Форматы:
        - feature:название:режиссер
        - cartoon:название:тип_анимации
        - series:название:режиссер:количество_серий
        """
        parts = data.split(':')
        if len(parts) < 2:
            raise ValueError("Неверный формат данных. Используйте: тип:название:параметры")
        
        movie_type = parts[0].lower()
        title = parts[1]
        
        if movie_type == "feature":
            if len(parts) < 3:
                raise ValueError("Для игрового фильма укажите: feature:название:режиссер")
            return FeatureFilm(title, parts[2])
        
        elif movie_type == "cartoon":
            if len(parts) < 3:
                raise ValueError("Для мультфильма укажите: cartoon:название:тип_анимации")
            return Cartoon(title, parts[2])
        
        elif movie_type == "series":
            if len(parts) < 4:
                raise ValueError("Для сериала укажите: series:название:режиссер:количество_серий")
            try:
                episodes = int(parts[3])
                return Series(title, parts[2], episodes)
            except ValueError:
                raise ValueError("Количество серий должно быть числом")
        
        else:
            raise ValueError(f"Неизвестный тип фильма: {movie_type}. Допустимые: feature, cartoon, series")
    
    def process_commands_from_file(self, filename: str) -> None:
        """Обрабатывает команды из файла"""
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                print(f"Чтение команд из файла: {filename}")
                print("="*60)
                
                for line_num, line in enumerate(file, 1):
                    line = line.strip()
                    # Пропускаем пустые строки и комментарии
                    if not line or line.startswith('#'):
                        continue
                    
                    print(f"[Строка {line_num}] >>> {line}")
                    self._process_command(line)
                    
                print("="*60)
                print("Обработка файла завершена")
                
        except FileNotFoundError:
            print(f"Ошибка: Файл {filename} не найден")
        except Exception as e:
            print(f"Ошибка при чтении файла: {e}")
    
    def _process_command(self, command: str) -> None:
        """Обрабатывает одну команду"""
        try:
            if command.startswith("ADD "):
                self.add_movie(command[4:])
            elif command.startswith("REM "):
                self.remove_movies(command[4:])
            elif command == "PRINT":
                self.print_movies()
            else:
                print(f"Неизвестная команда: {command}")
        except Exception as e:
            print(f"Ошибка выполнения команды '{command}': {e}")