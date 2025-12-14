"""
Простая игра с различными типами оружия для бойца.

Демонстрирует применение принципа открытости/закрытости:
новые типы оружия можно легко добавлять без изменения
существующих классов бойцов и механизма боя.
"""
from abc import ABC, abstractmethod
from typing import Optional


class Weapon(ABC):
    """Абстрактный класс для оружия."""

    @abstractmethod
    def attack(self) -> str:
        """
        Абстрактный метод атаки.

        Returns:
            str: Описание атаки оружием
        """
        pass


class Sword(Weapon):
    """Класс меча."""

    def attack(self) -> str:
        """
        Атака мечом.

        Returns:
            str: Описание атаки мечом
        """
        return "Боец наносит удар мечом."


class Bow(Weapon):
    """Класс лука."""

    def attack(self) -> str:
        """
        Атака из лука.

        Returns:
            str: Описание атаки из лука
        """
        return "Боец наносит удар из лука."


class Fighter:
    """Класс бойца."""

    def __init__(self, weapon: Optional[Weapon] = None):
        """
        Инициализация бойца.

        Args:
            weapon: Оружие бойца (по умолчанию None)
        """
        self._weapon = weapon

    def change_weapon(self, weapon: Weapon) -> None:
        """
        Изменить оружие бойца.

        Args:
            weapon: Новое оружие
        """
        self._weapon = weapon

    def attack(self) -> str:
        """
        Атака бойца текущим оружием.

        Returns:
            str: Описание атаки

        Raises:
            ValueError: Если у бойца нет оружия
        """
        if self._weapon is None:
            raise ValueError("У бойца нет оружия!")
        return self._weapon.attack()

    def get_weapon_name(self) -> str:
        """
        Получить название текущего оружия.

        Returns:
            str: Название оружия
        """
        if self._weapon is None:
            return "нет оружия"
        return self._weapon.__class__.__name__


class Monster:
    """Класс монстра."""

    def __init__(self, name: str = "Монстр", health: int = 100):
        """
        Инициализация монстра.

        Args:
            name: Имя монстра
            health: Здоровье монстра
        """
        self.name = name
        self.health = health

    def take_damage(self, damage: int) -> None:
        """
        Получить урон.

        Args:
            damage: Количество урона
        """
        self.health -= damage
        if self.health < 0:
            self.health = 0

    def is_defeated(self) -> bool:
        """
        Проверить, побежден ли монстр.

        Returns:
            bool: True если монстр побежден, иначе False
        """
        return self.health <= 0


def battle(fighter: Fighter, monster: Monster) -> None:
    """
    Провести бой между бойцом и монстром.

    Args:
        fighter: Боец
        monster: Монстр
    """
    weapon_name = fighter.get_weapon_name().lower()
    if weapon_name == "sword":
        weapon_name = "меч"
    elif weapon_name == "bow":
        weapon_name = "лук"
    
    print(f"Боец выбирает {weapon_name}.")
    print(fighter.attack())
    monster.take_damage(monster.health)  # Монстр побеждается сразу
    print(f"{monster.name} побежден!")
    print()


def main():
    """Основная функция для демонстрации игры."""
    fighter = Fighter()
    monster = Monster()

    # Бой с мечом
    sword = Sword()
    fighter.change_weapon(sword)
    battle(fighter, monster)

    # Создаем нового монстра для следующего боя
    monster = Monster()

    # Бой с луком
    bow = Bow()
    fighter.change_weapon(bow)
    battle(fighter, monster)


if __name__ == "__main__":
    main()

