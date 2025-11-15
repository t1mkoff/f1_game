"""
Класс для представления чемпионата F1
"""
from typing import List
from track import Track
from team import Team
from race import Race


class Championship:
    """Класс чемпионата с несколькими гонками"""
    
    def __init__(self, name: str, tracks: List[Track], teams: List[Team]):
        """
        Инициализация чемпионата
        
        Args:
            name: Название чемпионата
            tracks: Список трасс
            teams: Список команд
        """
        self.name = name
        self.tracks = tracks
        self.teams = teams
        self.races = []
        self.completed_races = 0
    
    def add_track(self, track: Track):
        """Добавляет трассу в чемпионат"""
        self.tracks.append(track)
    
    def run_race(self, track_index: int = None, randomness: float = 0.15) -> Race:
        """
        Проводит гонку
        
        Args:
            track_index: Индекс трассы (если None, берется следующая)
            randomness: Уровень случайности в гонке
            
        Returns:
            Объект Race с результатами
        """
        if track_index is None:
            track_index = self.completed_races
        
        if track_index >= len(self.tracks):
            raise ValueError(f"Нет трассы с индексом {track_index}")
        
        track = self.tracks[track_index]
        race = Race(track, self.teams)
        race.simulate(randomness)
        self.races.append(race)
        self.completed_races += 1
        
        return race
    
    def run_all_races(self, randomness: float = 0.15) -> List[Race]:
        """
        Проводит все гонки чемпионата
        
        Args:
            randomness: Уровень случайности в гонках
            
        Returns:
            Список всех гонок
        """
        for i in range(len(self.tracks)):
            self.run_race(i, randomness)
        return self.races
    
    def get_driver_standings(self) -> List[tuple]:
        """
        Возвращает турнирную таблицу пилотов
        
        Returns:
            Список кортежей (пилот, очки, позиция)
        """
        all_drivers = []
        for team in self.teams:
            all_drivers.extend(team.drivers)
        
        # Сортируем по очкам
        standings = sorted(all_drivers, key=lambda d: d.points, reverse=True)
        
        result = []
        for position, driver in enumerate(standings, start=1):
            result.append((driver, driver.points, position))
        
        return result
    
    def get_team_standings(self) -> List[tuple]:
        """
        Возвращает турнирную таблицу команд
        
        Returns:
            Список кортежей (команда, очки, позиция)
        """
        standings = sorted(self.teams, key=lambda t: t.points, reverse=True)
        
        result = []
        for position, team in enumerate(standings, start=1):
            result.append((team, team.points, position))
        
        return result
    
    def __str__(self) -> str:
        return f"{self.name} - {len(self.tracks)} races, {len(self.teams)} teams, " \
               f"Completed: {self.completed_races}/{len(self.tracks)}"
    
    def __repr__(self) -> str:
        return f"Championship(name='{self.name}', tracks={len(self.tracks)}, teams={len(self.teams)})"

