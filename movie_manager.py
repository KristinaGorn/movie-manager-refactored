from typing import List
from movie_classes import Movie
from utils.movie_factory import MovieFactory
from utils.formatter import OutputFormatter  # Добавляем импорт


class MovieManager:
    def __init__(self):
        self.movies: List[Movie] = []
        self.factory = MovieFactory()
        self.formatter = OutputFormatter()  # Добавляем форматировщик
    
    def add_movie(self, data: str) -> None:
        """Добавляет фильм в коллекцию"""
        try:
            movie = self.factory.create_movie(data)
            self.movies.append(movie)
            # Используем форматировщик вместо прямого вывода
            print(self.formatter.format_operation_result('add', movie=movie))
        except Exception as e:
            print(f"❌ Ошибка при добавлении фильма: {e}")
    
    def remove_movies(self, condition: str) -> None:
        """Удаляет фильмы по условию"""
        initial_count = len(self.movies)
        self.movies = [movie for movie in self.movies if not movie.matches_condition(condition)]
        removed_count = initial_count - len(self.movies)
        # Используем форматировщик вместо прямого вывода
        print(self.formatter.format_operation_result('remove', count=removed_count))
    
    def print_movies(self) -> None:
        """Выводит все фильмы в коллекции"""
        # Используем форматировщик для вывода списка
        print(self.formatter.format_movie_list(self.movies))
    
    def process_commands_from_file(self, filename: str) -> None:
        """Обрабатывает команды из файла"""
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                # Используем форматировщик для заголовка
                print(self.formatter.format_file_processing_header(filename))
                
                for line_num, line in enumerate(file, 1):
                    line = line.strip()
                    if not line or line.startswith('#'):
                        continue
                    
                    # Используем форматировщик для команд
                    print(self.formatter.format_command_execution(line_num, line))
                    self._process_command(line)
                
                # Используем форматировщик для завершения
                print(self.formatter.format_operation_result('process'))
                
        except FileNotFoundError:
            print(f"❌ Ошибка: Файл {filename} не найден")
        except Exception as e:
            print(f"❌ Ошибка при чтении файла: {e}")
    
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
                print(f"⚠️  Неизвестная команда: {command}")
        except Exception as e:
            print(f"❌ Ошибка выполнения команды '{command}': {e}")