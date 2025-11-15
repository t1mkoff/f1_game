"""
Класс для представления команды F1
"""
from driver import Driver


class Team:
    """Класс команды с двумя пилотами"""
    
    def __init__(self, name: str, driver1: Driver, driver2: Driver):
        """
        Инициализация команды
        
        Args:
            name: Название команды
            driver1: Первый пилот
            driver2: Второй пилот
        """
        self.name = name
        self.driver1 = driver1
        self.driver2 = driver2
        self.drivers = [driver1, driver2]
        
        # Очки команды в чемпионате
        self.points = 0
    
    def get_team_strength(self) -> float:
        """Вычисляет общую силу команды"""
        return (self.driver1.get_overall_skill() + 
                self.driver2.get_overall_skill()) / 2
    
    def add_points(self, points: int):
        """Добавляет очки команде"""
        self.points += points
    
    def __str__(self) -> str:
        return f"{self.name} - {self.driver1.name} & {self.driver2.name} (Points: {self.points})"
    
    def __repr__(self) -> str:
        return f"Team(name='{self.name}', driver1={self.driver1.name}, driver2={self.driver2.name})"

