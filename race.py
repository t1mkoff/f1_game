"""
Класс для представления гонки F1
"""
import random
from typing import List, Dict, Tuple
from track import Track
from driver import Driver
from team import Team


class Race:
    """Класс гонки с симуляцией результатов"""
    
    # Система очков F1 (позиция: очки)
    POINTS_SYSTEM = {
        1: 25, 2: 18, 3: 15, 4: 12, 5: 10,
        6: 8, 7: 6, 8: 4, 9: 2, 10: 1
    }
    
    def __init__(self, track: Track, teams: List[Team]):
        """
        Инициализация гонки
        
        Args:
            track: Трасса для гонки
            teams: Список команд-участниц
        """
        self.track = track
        self.teams = teams
        self.drivers = []
        
        # Собираем всех пилотов из команд
        for team in teams:
            self.drivers.extend(team.drivers)
        
        # Результаты гонки (позиция: пилот)
        self.results = []
        # Детальная информация о гонке
        self.race_details = []
    
    def simulate(self, randomness: float = 0.15) -> List[Tuple[Driver, int]]:
        """
        Симулирует гонку
        
        Args:
            randomness: Уровень случайности (0-1), влияет на непредсказуемость
            
        Returns:
            Список кортежей (пилот, позиция)
        """
        # Вычисляем производительность каждого пилота на этой трассе
        driver_performances = []
        
        for driver in self.drivers:
            base_performance = driver.get_track_performance(self.track.difficulty)
            
            # Добавляем случайность для реалистичности
            random_factor = random.uniform(1 - randomness, 1 + randomness)
            final_performance = base_performance * random_factor
            
            driver_performances.append((driver, final_performance))
        
        # Сортируем по производительности (лучший первый)
        driver_performances.sort(key=lambda x: x[1], reverse=True)
        
        # Назначаем позиции
        self.results = []
        for position, (driver, performance) in enumerate(driver_performances, start=1):
            driver.current_position = position
            driver.race_results.append(position)
            self.results.append((driver, position))
            
            # Начисляем очки
            points = self.POINTS_SYSTEM.get(position, 0)
            driver.points += points
            
            # Добавляем очки команде
            for team in self.teams:
                if driver in team.drivers:
                    team.add_points(points)
                    break
        
        return self.results
    
    def get_results(self) -> List[Tuple[Driver, int, int]]:
        """
        Возвращает результаты гонки
        
        Returns:
            Список кортежей (пилот, позиция, очки)
        """
        results = []
        for driver, position in self.results:
            points = self.POINTS_SYSTEM.get(position, 0)
            results.append((driver, position, points))
        return results
    
    def __str__(self) -> str:
        return f"Race at {self.track.name} - {len(self.drivers)} drivers"
    
    def __repr__(self) -> str:
        return f"Race(track={self.track.name}, drivers={len(self.drivers)})"

