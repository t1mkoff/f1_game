"""
Главный файл для запуска F1 Manager
"""
from championship import Championship
from data_generator import create_sample_championship
from visualizer import F1Visualizer
import random


def print_race_results(race):
    """Выводит результаты гонки в консоль"""
    print(f"\n{'='*60}")
    print(f"ГОНКА: {race.track.name}")
    print(f"{'='*60}")
    print(f"Трасса: {race.track.length} км, {race.track.laps} кругов")
    print(f"Сложность: {race.track.difficulty:.1f}")
    print(f"{'='*60}\n")
    
    results = race.get_results()
    print(f"{'Поз.':<6} {'Пилот':<25} {'Очки':<8} {'Команда':<20}")
    print("-" * 60)
    
    for driver, position, points in results:
        # Находим команду пилота
        team_name = "Unknown"
        for team in race.teams:
            if driver in team.drivers:
                team_name = team.name
                break
        
        medal = ""
        if position == 1:
            medal = "🥇"
        elif position == 2:
            medal = "🥈"
        elif position == 3:
            medal = "🥉"
        
        print(f"{position:<3} {medal:<3} {driver.name:<25} {points:<8} {team_name:<20}")


def print_championship_standings(championship):
    """Выводит турнирные таблицы в консоль"""
    print(f"\n{'='*70}")
    print(f"ТУРНИРНАЯ ТАБЛИЦА ПИЛОТОВ")
    print(f"{'='*70}\n")
    
    driver_standings = championship.get_driver_standings()
    print(f"{'Поз.':<6} {'Пилот':<25} {'Очки':<8} {'Команда':<20}")
    print("-" * 70)
    
    for driver, points, position in driver_standings:
        team_name = "Unknown"
        for team in championship.teams:
            if driver in team.drivers:
                team_name = team.name
                break
        
        print(f"{position:<6} {driver.name:<25} {points:<8} {team_name:<20}")
    
    print(f"\n{'='*70}")
    print(f"ТУРНИРНАЯ ТАБЛИЦА КОМАНД")
    print(f"{'='*70}\n")
    
    team_standings = championship.get_team_standings()
    print(f"{'Поз.':<6} {'Команда':<30} {'Очки':<8}")
    print("-" * 70)
    
    for team, points, position in team_standings:
        print(f"{position:<6} {team.name:<30} {points:<8}")


def main():
    """Главная функция"""
    print("🏎️  F1 MANAGER - Симулятор чемпионата Формулы 1")
    print("=" * 70)
    
    # Создаем чемпионат
    num_races = int(input("Введите количество гонок в чемпионате (по умолчанию 10): ") or "10")
    championship, teams, tracks = create_sample_championship(num_races)
    
    print(f"\nЧемпионат создан: {championship.name}")
    print(f"Команд: {len(teams)}")
    print(f"Гонок: {len(tracks)}")
    
    # Спрашиваем, как проводить гонки
    print("\nВыберите режим:")
    print("1. Провести все гонки автоматически")
    print("2. Проводить гонки по одной с визуализацией")
    print("3. Провести все гонки и показать финальные результаты")
    
    choice = input("\nВаш выбор (1/2/3): ").strip()
    
    if choice == "1":
        # Проводим все гонки
        print("\n🏁 Начинаем чемпионат...\n")
        championship.run_all_races(randomness=0.15)
        
        # Показываем результаты каждой гонки
        for i, race in enumerate(championship.races, 1):
            print_race_results(race)
        
        # Финальные таблицы
        print_championship_standings(championship)
        
        # Визуализация
        show_viz = input("\nПоказать визуализацию? (y/n): ").strip().lower()
        if show_viz == 'y':
            visualizer = F1Visualizer(championship)
            visualizer.show_driver_standings()
            visualizer.show_team_standings()
            visualizer.show_championship_progress()
    
    elif choice == "2":
        # Проводим гонки по одной
        visualizer = F1Visualizer(championship)
        
        for i in range(len(tracks)):
            print(f"\n🏁 Гонка {i+1}/{len(tracks)}")
            race = championship.run_race(i, randomness=0.15)
            print_race_results(race)
            
            # Показываем текущие таблицы
            print_championship_standings(championship)
            
            # Визуализация
            show_viz = input("\nПоказать визуализацию этой гонки? (y/n): ").strip().lower()
            if show_viz == 'y':
                visualizer.show_race_results(race)
                visualizer.show_championship_progress()
            
            if i < len(tracks) - 1:
                input("\nНажмите Enter для следующей гонки...")
    
    elif choice == "3":
        # Проводим все гонки и показываем только финальные результаты
        print("\n🏁 Проводим все гонки...\n")
        championship.run_all_races(randomness=0.15)
        
        print_championship_standings(championship)
        
        # Визуализация
        visualizer = F1Visualizer(championship)
        visualizer.show_driver_standings()
        visualizer.show_team_standings()
        visualizer.show_championship_progress()
    
    else:
        print("Неверный выбор. Запускаем режим по умолчанию (все гонки)...")
        championship.run_all_races(randomness=0.15)
        print_championship_standings(championship)
    
    print("\n🏁 Чемпионат завершен! Спасибо за игру!")


if __name__ == "__main__":
    main()

