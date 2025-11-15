"""
Модуль визуализации для F1 Manager
Использует matplotlib для отображения результатов
"""
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Rectangle, Circle
import numpy as np
from typing import List, Tuple
from driver import Driver
from team import Team
from race import Race
from championship import Championship


class F1Visualizer:
    """Класс для визуализации F1 чемпионата"""
    
    def __init__(self, championship: Championship):
        """
        Инициализация визуализатора
        
        Args:
            championship: Объект чемпионата для визуализации
        """
        self.championship = championship
        self.fig = None
        self.axes = None
    
    def show_driver_standings(self, top_n: int = 20):
        """
        Показывает турнирную таблицу пилотов
        
        Args:
            top_n: Количество пилотов для отображения
        """
        standings = self.championship.get_driver_standings()[:top_n]
        
        drivers = [s[0].name for s in standings]
        points = [s[1] for s in standings]
        positions = [s[2] for s in standings]
        
        fig, ax = plt.subplots(figsize=(12, 8))
        
        # Создаем горизонтальный бар-график
        y_pos = np.arange(len(drivers))
        colors = plt.cm.viridis(np.linspace(0, 1, len(drivers)))
        
        bars = ax.barh(y_pos, points, color=colors)
        
        # Добавляем значения на столбцы
        for i, (bar, point, pos) in enumerate(zip(bars, points, positions)):
            ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
                   f'#{pos} - {point} pts', 
                   ha='left', va='center', fontweight='bold')
        
        ax.set_yticks(y_pos)
        ax.set_yticklabels(drivers)
        ax.set_xlabel('Очки', fontsize=12, fontweight='bold')
        ax.set_title('Турнирная таблица пилотов', fontsize=16, fontweight='bold')
        ax.grid(axis='x', alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def show_team_standings(self):
        """Показывает турнирную таблицу команд"""
        standings = self.championship.get_team_standings()
        
        teams = [s[0].name for s in standings]
        points = [s[1] for s in standings]
        positions = [s[2] for s in standings]
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        y_pos = np.arange(len(teams))
        colors = plt.cm.Set3(np.linspace(0, 1, len(teams)))
        
        bars = ax.barh(y_pos, points, color=colors)
        
        for i, (bar, point, pos) in enumerate(zip(bars, points, positions)):
            ax.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2,
                   f'#{pos} - {point} pts', 
                   ha='left', va='center', fontweight='bold')
        
        ax.set_yticks(y_pos)
        ax.set_yticklabels(teams)
        ax.set_xlabel('Очки', fontsize=12, fontweight='bold')
        ax.set_title('Турнирная таблица команд', fontsize=16, fontweight='bold')
        ax.grid(axis='x', alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def show_race_results(self, race: Race):
        """
        Показывает результаты конкретной гонки
        
        Args:
            race: Объект гонки
        """
        results = race.get_results()
        
        drivers = [r[0].name for r in results]
        positions = [r[1] for r in results]
        points = [r[2] for r in results]
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))
        
        # График позиций
        y_pos = np.arange(len(drivers))
        colors = ['gold' if p == 1 else 'silver' if p == 2 else '#CD7F32' if p == 3 
                 else plt.cm.viridis(p/len(drivers)) for p in positions]
        
        bars1 = ax1.barh(y_pos, [21-p for p in positions], color=colors)
        ax1.set_yticks(y_pos)
        ax1.set_yticklabels([f"P{p} - {d}" for p, d in zip(positions, drivers)])
        ax1.set_xlabel('Позиция', fontsize=12, fontweight='bold')
        ax1.set_title(f'Результаты гонки: {race.track.name}', fontsize=14, fontweight='bold')
        ax1.set_xlim(0, 20)
        ax1.invert_xaxis()
        
        # График очков
        bars2 = ax2.barh(y_pos, points, color=colors)
        for i, (bar, point) in enumerate(zip(bars2, points)):
            if point > 0:
                ax2.text(bar.get_width() + 0.2, bar.get_y() + bar.get_height()/2,
                        f'{point} pts', ha='left', va='center', fontweight='bold')
        
        ax2.set_yticks(y_pos)
        ax2.set_yticklabels([f"P{positions[i]} - {d}" for i, d in enumerate(drivers)])
        ax2.set_xlabel('Очки', fontsize=12, fontweight='bold')
        ax2.set_title('Очки за гонку', fontsize=14, fontweight='bold')
        ax2.grid(axis='x', alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def show_championship_progress(self):
        """Показывает прогресс чемпионата с накоплением очков"""
        if not self.championship.races:
            print("Еще не было проведено гонок")
            return
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
        
        # График накопления очков пилотов
        all_drivers = []
        for team in self.championship.teams:
            all_drivers.extend(team.drivers)
        
        # Собираем данные по гонкам
        races_completed = len(self.championship.races)
        race_names = [f"Гонка {i+1}\n{r.track.name}" for i, r in enumerate(self.championship.races)]
        
        # Топ-10 пилотов
        top_drivers = sorted(all_drivers, key=lambda d: d.points, reverse=True)[:10]
        
        for driver in top_drivers:
            cumulative_points = []
            current_points = 0
            for race in self.championship.races:
                for result_driver, position, points in race.get_results():
                    if result_driver == driver:
                        current_points += points
                        break
                cumulative_points.append(current_points)
            
            ax1.plot(range(1, races_completed + 1), cumulative_points, 
                    marker='o', label=driver.name, linewidth=2)
        
        ax1.set_xlabel('Гонка', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Накопленные очки', fontsize=12, fontweight='bold')
        ax1.set_title('Прогресс чемпионата - Топ 10 пилотов', fontsize=14, fontweight='bold')
        ax1.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        ax1.grid(True, alpha=0.3)
        ax1.set_xticks(range(1, races_completed + 1))
        if races_completed <= 10:
            ax1.set_xticklabels([f"Г{i+1}" for i in range(races_completed)])
        
        # График накопления очков команд
        for team in self.championship.teams:
            cumulative_points = []
            current_points = 0
            for race in self.championship.races:
                for result_driver, position, points in race.get_results():
                    if result_driver in team.drivers:
                        current_points += points
                cumulative_points.append(current_points)
            
            ax2.plot(range(1, races_completed + 1), cumulative_points, 
                    marker='s', label=team.name, linewidth=2)
        
        ax2.set_xlabel('Гонка', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Накопленные очки', fontsize=12, fontweight='bold')
        ax2.set_title('Прогресс чемпионата - Команды', fontsize=14, fontweight='bold')
        ax2.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        ax2.grid(True, alpha=0.3)
        ax2.set_xticks(range(1, races_completed + 1))
        if races_completed <= 10:
            ax2.set_xticklabels([f"Г{i+1}" for i in range(races_completed)])
        
        plt.tight_layout()
        plt.show()
    
    def animate_race(self, race: Race, interval: int = 500):
        """
        Анимирует гонку (показывает изменение позиций)
        
        Args:
            race: Объект гонки
            interval: Интервал между кадрами в миллисекундах
        """
        # Для анимации нужны промежуточные данные
        # В реальной реализации можно симулировать гонку по кругам
        # Здесь показываем финальные результаты с анимацией появления
        
        results = race.get_results()
        drivers = [r[0].name for r in results]
        positions = [r[1] for r in results]
        
        fig, ax = plt.subplots(figsize=(12, 8))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, len(drivers) + 1)
        ax.set_title(f'Гонка: {race.track.name}', fontsize=16, fontweight='bold')
        ax.axis('off')
        
        bars = []
        texts = []
        
        def animate(frame):
            if frame < len(drivers):
                # Показываем пилотов по мере их финиширования
                idx = frame
                y_pos = len(drivers) - idx
                
                color = 'gold' if positions[idx] == 1 else 'silver' if positions[idx] == 2 else '#CD7F32' if positions[idx] == 3 else 'lightblue'
                
                bar = ax.barh(y_pos, 8, color=color, alpha=0.7)
                text = ax.text(1, y_pos, f"P{positions[idx]} - {drivers[idx]}", 
                              va='center', fontsize=10, fontweight='bold')
                
                bars.append(bar)
                texts.append(text)
            
            return bars + texts
        
        anim = animation.FuncAnimation(fig, animate, frames=len(drivers)+1, 
                                      interval=interval, repeat=False, blit=False)
        plt.tight_layout()
        plt.show()
    
    def show_driver_statistics(self, driver: Driver):
        """
        Показывает статистику конкретного пилота
        
        Args:
            driver: Объект пилота
        """
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(14, 10))
        
        # Характеристики пилота
        skills = ['Speed', 'Cornering', 'Experience', 'Defense']
        values = [driver.speed, driver.cornering, driver.experience, driver.defense]
        colors = ['red', 'blue', 'green', 'orange']
        
        bars = ax1.bar(skills, values, color=colors, alpha=0.7)
        ax1.set_ylim(0, 100)
        ax1.set_ylabel('Значение', fontweight='bold')
        ax1.set_title(f'Характеристики: {driver.name}', fontweight='bold')
        ax1.grid(axis='y', alpha=0.3)
        
        for bar, val in zip(bars, values):
            ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                    f'{val:.1f}', ha='center', va='bottom', fontweight='bold')
        
        # Радарная диаграмма
        angles = np.linspace(0, 2 * np.pi, len(skills), endpoint=False).tolist()
        values_radar = values + [values[0]]  # Замыкаем круг
        angles_radar = angles + [angles[0]]
        
        ax2.plot(angles_radar, values_radar, 'o-', linewidth=2, color='blue')
        ax2.fill(angles_radar, values_radar, alpha=0.25, color='blue')
        ax2.set_xticks(angles)
        ax2.set_xticklabels(skills)
        ax2.set_ylim(0, 100)
        ax2.set_title('Профиль навыков', fontweight='bold')
        ax2.grid(True)
        
        # История позиций
        if driver.race_results:
            ax3.plot(range(1, len(driver.race_results) + 1), driver.race_results, 
                    marker='o', linewidth=2, markersize=8, color='red')
            ax3.set_xlabel('Гонка', fontweight='bold')
            ax3.set_ylabel('Позиция', fontweight='bold')
            ax3.set_title('История позиций', fontweight='bold')
            ax3.set_ylim(21, 0)  # Инвертируем ось Y (лучшая позиция сверху)
            ax3.grid(True, alpha=0.3)
            ax3.set_xticks(range(1, len(driver.race_results) + 1))
        else:
            ax3.text(0.5, 0.5, 'Нет данных о гонках', 
                    ha='center', va='center', transform=ax3.transAxes, fontsize=14)
            ax3.set_title('История позиций', fontweight='bold')
        
        # Общая информация
        ax4.axis('off')
        info_text = f"""
        Имя: {driver.name}
        Общий навык: {driver.get_overall_skill():.1f}
        Очки в чемпионате: {driver.points}
        Гонок завершено: {len(driver.race_results)}
        Средняя позиция: {np.mean(driver.race_results) if driver.race_results else 'N/A'}
        Лучшая позиция: {min(driver.race_results) if driver.race_results else 'N/A'}
        """
        ax4.text(0.1, 0.5, info_text, fontsize=12, verticalalignment='center',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        plt.suptitle(f'Статистика пилота: {driver.name}', fontsize=16, fontweight='bold', y=0.98)
        plt.tight_layout()
        plt.show()

