"""
Класс для представления пилота F1
"""
from typing import Dict


class Driver:
    """Класс пилота с характеристиками"""
    
    def __init__(self, name: str, speed: float, cornering: float, 
                 experience: float, defense: float):
        """
        Инициализация пилота
        
        Args:
            name: Имя пилота
            speed: Скорость (0-100)
            cornering: Прохождение поворотов (0-100)
            experience: Опыт (0-100)
            defense: Защита позиции (0-100)
        """
        self.name = name
        self.speed = max(0, min(100, speed))  # Ограничение 0-100
        self.cornering = max(0, min(100, cornering))
        self.experience = max(0, min(100, experience))
        self.defense = max(0, min(100, defense))
        
        # Позиция в текущей гонке
        self.current_position = None
        # Очки в чемпионате
        self.points = 0
        # История позиций в гонках
        self.race_results = []
    
    def get_overall_skill(self) -> float:
        """Вычисляет общий навык пилота"""
        return (self.speed * 0.3 + 
                self.cornering * 0.3 + 
                self.experience * 0.25 + 
                self.defense * 0.15)
    
    def get_track_performance(self, track_difficulty: float) -> float:
        """
        Вычисляет производительность на конкретной трассе
        
        Args:
            track_difficulty: Сложность трассы (0-100)
            
        Returns:
            Производительность пилота на трассе
        """
        # Чем сложнее трасса, тем важнее cornering и experience
        difficulty_factor = track_difficulty / 100
        
        performance = (
            self.speed * (1 - difficulty_factor * 0.3) +
            self.cornering * (1 + difficulty_factor * 0.4) +
            self.experience * (1 + difficulty_factor * 0.2) +
            self.defense * 0.1
        )
        
        return performance
    
    def __str__(self) -> str:
        return f"{self.name} (Speed: {self.speed:.1f}, Cornering: {self.cornering:.1f}, " \
               f"Experience: {self.experience:.1f}, Defense: {self.defense:.1f})"
    
    def __repr__(self) -> str:
        return f"Driver(name='{self.name}', speed={self.speed}, cornering={self.cornering}, " \
               f"experience={self.experience}, defense={self.defense})"

