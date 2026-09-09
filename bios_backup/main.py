"""
BIOS Backup — Универсальный создатель резервной копии BIOS
"""
import sys
import os
from core.detect import Detect
from core.backup import Backup
from core.power import Power
from core.logger import Logger

def show_warning():
    print("=" * 70)
    print("⚠️  ПРЕДУПРЕЖДЕНИЕ!")
    print("=" * 70)
    print()
    print("Этот проект — ТЕСТОВЫЙ и УЧЕБНЫЙ.")
    print()
    print("📌 ЧТО ДЕЛАЕТ ПРОГРАММА:")
    print("  ✅ Определяет модель и производителя ноутбука")
    print("  ✅ Проверяет питание и заряд батареи")
    print("  ✅ СОЗДАЁТ ТЕКСТОВЫЙ ФАЙЛ с информацией о BIOS")
    print("     (версия, дата, имя ПК)")
    print("  ✅ Запускает утилиту производителя (если установлена)")
    print()
    print("❌ ЧЕГО ПРОГРАММА НЕ ДЕЛАЕТ:")
    print("  ❌ НЕ создаёт ПОЛНЫЙ ОБРАЗ BIOS (дамп)")
    print("  ❌ НЕ позволяет восстановить BIOS при повреждении")
    print("  ❌ НЕ является заменой официальным утилитам")
    print()
    print("⚠️ ОТВЕТСТВЕННОСТЬ:")
    print("  Я НЕ НЕСУ ОТВЕТСТВЕННОСТИ за повреждения,")
    print("  потерю данных или другие проблемы.")
    print("  Использование — на ВАШ СОБСТВЕННЫЙ РИСК.")
    print()
    print("=" * 70)
    print()
    
    response = input("Продолжить? (да/нет): ").lower()
    if response != "да":
        print("❌ Выход...")
        sys.exit(0)

def main():
    show_warning()
    
    print("=" * 50)
    print("🛡️ BIOS Backup — Универсальный")
    print("=" * 50)
    
    # 1. Определяем систему
    print("\n🔍 Определение системы...")
    detect = Detect()
    system = detect.get_system_info()
    
    if not system:
        print("❌ Не удалось определить систему")
        return
    
    manufacturer = system['manufacturer']
    
    print(f"✅ Производитель: {manufacturer}")
    print(f"✅ Модель: {system['model']}")
    print(f"✅ BIOS версия: {system['bios_version']}")
    
    # 2. Проверяем питание
    print("\n⚡ Проверка питания...")
    power = Power()
    power_status = power.check()
    
    if "❌" in power_status:
        print(power_status)
        print("⚠️ Операция ОТМЕНЕНА")
        return
    else:
        print(power_status)
    
    # 3. Создаём бэкап
    print("\n💾 Создание бэкапа BIOS...")
    backup = Backup()
    result = backup.create(manufacturer)
    
    if result:
        print(result)
        print("\n📌 ВНИМАНИЕ: Это ТЕКСТОВЫЙ бэкап (информация о BIOS).")
        print("   Для ПОЛНОГО образа BIOS используйте утилиту производителя.")
    else:
        print("❌ Не удалось создать бэкап")
    
    # 4. Логирование
    logger = Logger()
    logger.log(f"Система: {manufacturer} {system['model']}")
    logger.log(f"BIOS: {system['bios_version']}")
    
    print("\n" + "=" * 50)
    print("✅ Завершено!")
    print("📋 Лог: logs/backup.log")
    print("=" * 50)

if __name__ == "__main__":
    main()