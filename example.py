"""
Пример использования F1 Manager
Демонстрирует основные возможности
"""
from championship import Championship
from data_generator import create_sample_championship
from visualizer import F1Visualizer


def example_basic_usage():
    """Базовый пример использования"""
    print("Пример 1: Базовое использование")
    print("=" * 50)
    
    # Создаем чемпионат из 5 гонок
    championship, teams, tracks = create_sample_championship(num_races=5)
    
    print(f"Создан чемпионат: {championship.name}")
    print(f"Команд: {len(teams)}")
    print(f"Гонок: {len(tracks)}")
    
    # Проводим все гонки
    championship.run_all_races(randomness=0.15)
    
    # Показываем результаты
    print("\nТоп-5 пилотов:")
    standings = championship.get_driver_standings()[:5]
    for driver, points, position in standings:
        print(f"{position}. {driver.name}: {points} очков")
    
    print("\nТоп-3 команды:")
    team_standings = championship.get_team_standings()[:3]
    for team, points, position in team_standings:
        print(f"{position}. {team.name}: {points} очков")


def example_custom_driver():
    """Пример создания кастомного пилота"""
    print("\nПример 2: Создание кастомного пилота")
    print("=" * 50)
    
    from driver import Driver
    from team import Team
    
    # Создаем пилота с высокими характеристиками
    super_driver = Driver("Super Driver", speed=95, cornering=90, experience=100, defense=85)
    
    print(f"Пилот: {super_driver}")
    print(f"Общий навык: {super_driver.get_overall_skill():.2f}")
    
    # Тестируем на разных трассах
    from track import Track
    
    easy_track = Track("Easy Track", 5.0, 50, 30)
    hard_track = Track("Hard Track", 5.0, 50, 85)
    
    print(f"\nПроизводительность на легкой трассе: {super_driver.get_track_performance(easy_track.difficulty):.2f}")
    print(f"Производительность на сложной трассе: {super_driver.get_track_performance(hard_track.difficulty):.2f}")


def example_single_race():
    """Пример проведения одной гонки"""
    print("\nПример 3: Проведение одной гонки")
    print("=" * 50)
    
    from race import Race
    from track import Track
    from data_generator import generate_teams
    
    # Создаем команды
    teams = generate_teams()
    
    # Создаем трассу
    monaco = Track("Monaco", 3.337, 78, 85)
    
    # Проводим гонку
    race = Race(monaco, teams)
    race.simulate(randomness=0.15)
    
    # Показываем топ-3
    results = race.get_results()[:3]
    print(f"Гонка на {monaco.name}:")
    for driver, position, points in results:
        medal = "🥇" if position == 1 else "🥈" if position == 2 else "🥉"
        print(f"{medal} P{position}: {driver.name} - {points} очков")


def example_visualization():
    """Пример визуализации (требует matplotlib)"""
    print("\nПример 4: Визуализация")
    print("=" * 50)
    
    championship, _, _ = create_sample_championship(num_races=8)
    championship.run_all_races(randomness=0.15)
    
    visualizer = F1Visualizer(championship)
    
    print("Доступные методы визуализации:")
    print("- show_driver_standings() - таблица пилотов")
    print("- show_team_standings() - таблица команд")
    print("- show_championship_progress() - прогресс чемпионата")
    print("- show_race_results(race) - результаты гонки")
    print("- show_driver_statistics(driver) - статистика пилота")
    
    # Раскомментируйте для показа графиков:
    # visualizer.show_driver_standings()
    # visualizer.show_team_standings()
    # visualizer.show_championship_progress()


if __name__ == "__main__":
    example_basic_usage()
    example_custom_driver()
    example_single_race()
    example_visualization()
    
    print("\n" + "=" * 50)
    print("Все примеры выполнены!")
    print("Запустите main.py для полной игры")

