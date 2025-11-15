"""
Модуль для генерации тестовых данных F1
"""
import random
from driver import Driver
from team import Team
from track import Track


def generate_drivers() -> list:
    """Генерирует список пилотов с случайными характеристиками"""
    driver_names = [
        "Max Verstappen", "Lewis Hamilton", "Charles Leclerc", "Sergio Perez",
        "Carlos Sainz", "Lando Norris", "George Russell", "Fernando Alonso",
        "Esteban Ocon", "Pierre Gasly", "Valtteri Bottas", "Daniel Ricciardo",
        "Sebastian Vettel", "Lance Stroll", "Yuki Tsunoda", "Alexander Albon",
        "Nicholas Latifi", "Mick Schumacher", "Kevin Magnussen", "Guanyu Zhou"
    ]
    
    drivers = []
    for name in driver_names:
        # Генерируем характеристики (балансируем для реалистичности)
        speed = random.uniform(60, 95)
        cornering = random.uniform(60, 95)
        experience = random.uniform(50, 100)
        defense = random.uniform(50, 90)
        
        drivers.append(Driver(name, speed, cornering, experience, defense))
    
    return drivers


def generate_teams(drivers: list = None) -> list:
    """
    Генерирует команды из пилотов
    
    Args:
        drivers: Список пилотов (если None, генерируются автоматически)
    """
    if drivers is None:
        drivers = generate_drivers()
    
    team_names = [
        "Red Bull Racing", "Mercedes", "Ferrari", "McLaren",
        "Alpine", "AlphaTauri", "Aston Martin", "Williams",
        "Alfa Romeo", "Haas"
    ]
    
    teams = []
    random.shuffle(drivers)  # Перемешиваем для случайного распределения
    
    for i, team_name in enumerate(team_names):
        driver1 = drivers[i * 2]
        driver2 = drivers[i * 2 + 1]
        teams.append(Team(team_name, driver1, driver2))
    
    return teams


def generate_tracks() -> list:
    """Генерирует список трасс с различными характеристиками"""
    tracks_data = [
        ("Bahrain International Circuit", 5.412, 57, 45),
        ("Jeddah Corniche Circuit", 6.174, 50, 70),
        ("Albert Park Circuit", 5.303, 58, 40),
        ("Imola Circuit", 4.909, 63, 60),
        ("Miami International Autodrome", 5.412, 57, 50),
        ("Circuit de Barcelona-Catalunya", 4.675, 66, 55),
        ("Monaco Circuit", 3.337, 78, 85),
        ("Baku City Circuit", 6.003, 51, 65),
        ("Circuit Gilles Villeneuve", 4.361, 70, 50),
        ("Silverstone Circuit", 5.891, 52, 60),
        ("Red Bull Ring", 4.318, 71, 45),
        ("Circuit Paul Ricard", 5.842, 53, 50),
        ("Hungaroring", 4.381, 70, 55),
        ("Spa-Francorchamps", 7.004, 44, 75),
        ("Zandvoort Circuit", 4.259, 72, 60),
        ("Monza Circuit", 5.793, 53, 40),
        ("Marina Bay Circuit", 5.063, 61, 80),
        ("Suzuka Circuit", 5.807, 53, 70),
        ("Circuit of the Americas", 5.513, 56, 55),
        ("Autódromo Hermanos Rodríguez", 4.304, 71, 50),
        ("Interlagos Circuit", 4.309, 71, 60),
        ("Yas Marina Circuit", 5.554, 55, 45)
    ]
    
    tracks = []
    for name, length, laps, difficulty in tracks_data:
        tracks.append(Track(name, length, laps, difficulty))
    
    return tracks


def create_sample_championship(num_races: int = 10) -> tuple:
    """
    Создает примерный чемпионат
    
    Args:
        num_races: Количество гонок в чемпионате
        
    Returns:
        Кортеж (championship, teams, tracks)
    """
    from championship import Championship
    
    teams = generate_teams()
    all_tracks = generate_tracks()
    
    # Выбираем случайные трассы для чемпионата
    selected_tracks = random.sample(all_tracks, min(num_races, len(all_tracks)))
    
    championship = Championship("F1 World Championship 2024", selected_tracks, teams)
    
    return championship, teams, selected_tracks

