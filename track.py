"""
Класс для представления трассы F1
"""


class Track:
    """Класс трассы с характеристиками"""
    
    def __init__(self, name: str, length: float, laps: int, difficulty: float):
        """
        Инициализация трассы
        
        Args:
            name: Название трассы
            length: Длина одного круга в км
            laps: Количество кругов
            difficulty: Сложность трассы (0-100)
        """
        self.name = name
        self.length = max(0, length)  # Длина в км
        self.laps = max(1, int(laps))  # Минимум 1 круг
        self.difficulty = max(0, min(100, difficulty))  # Ограничение 0-100
        
        # Общая длина гонки
        self.total_distance = self.length * self.laps
    
    def get_race_time_factor(self) -> float:
        """
        Фактор времени гонки (влияет на длительность симуляции)
        Чем больше кругов и длина, тем дольше гонка
        """
        return self.total_distance / 100  # Нормализация
    
    def __str__(self) -> str:
        return f"{self.name} - {self.length}km, {self.laps} laps, Difficulty: {self.difficulty:.1f}"
    
    def __repr__(self) -> str:
        return f"Track(name='{self.name}', length={self.length}, laps={self.laps}, difficulty={self.difficulty})"

