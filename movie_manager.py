from typing import List
from movie_classes import Movie
# Добавляем импорт MovieFactory
from utils.movie_factory import MovieFactory

class MovieManager:
    def __init__(self):
        self.movies: List[Movie] = []
        # Используем фабрику вместо прямого создания
        self.factory = MovieFactory()
    
    def add_movie(self, data: str) -> None:
        """Добавляет фильм в коллекцию"""
        try:
            # Используем фабрику для создания фильма
            movie = self.factory.create_movie(data)
            self.movies.append(movie)
            print(f"Добавлен: {movie}")
        except Exception as e:
            print(f"Ошибка при добавлении фильма: {e}")
    
    # Остальные методы остаются без изменений...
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