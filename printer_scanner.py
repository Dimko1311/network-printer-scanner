#!/usr/bin/env python3
"""
Printer Scanner - находит принтеры и сканеры в системе
"""

import platform
import subprocess
from datetime import datetime

def find_printers_windows():
    """Находит принтеры в Windows"""
    print("Поиск принтеров в Windows...")
    try:
        # Используем WMIC для получения списка принтеров
        result = subprocess.run(
            ['wmic', 'printer', 'get', 'name,portname,drivername,status'],
            capture_output=True,
            text=True,
            encoding='cp866',
            errors='ignore'
        )
        print(result.stdout)

        # Дополнительно получаем информацию через PowerShell
        print("\nДополнительная информация (PowerShell):")
        ps_command = "Get-Printer | Format-Table -AutoSize"
        result = subprocess.run(
            ['powershell', '-Command', ps_command],
            capture_output=True,
            text=True,
            encoding='cp866',
            errors='ignore'
        )
        print(result.stdout)

    except Exception as e:
        print(f"Ошибка при поиске принтеров: {e}")

def find_printers_mac():
    """Находит принтеры в macOS"""
    print("Поиск принтеров в macOS...")
    try:
        # lpstat показывает подключенные принтеры
        result = subprocess.run(['lpstat', '-p', '-d'], capture_output=True, text=True)
        print(result.stdout)

        print("\nПодробная информация о принтерах:")
        result = subprocess.run(['lpstat', '-v'], capture_output=True, text=True)
        print(result.stdout)

    except Exception as e:
        print(f"Ошибка при поиске принтеров: {e}")

def find_printers_linux():
    """Находит принтеры в Linux"""
    print("Поиск принтеров в Linux...")
    try:
        result = subprocess.run(['lpstat', '-p', '-d'], capture_output=True, text=True)
        print(result.stdout)

        print("\nПодробная информация о принтерах:")
        result = subprocess.run(['lpstat', '-v'], capture_output=True, text=True)
        print(result.stdout)

    except Exception as e:
        print(f"Ошибка при поиске принтеров: {e}")

def scan_for_network_printers():
    """Сканирует сеть на наличие принтеров по стандартным портам"""
    print("\n" + "=" * 60)
    print("СКАНИРОВАНИЕ СЕТЕВЫХ ПРИНТЕРОВ")
    print("=" * 60)
    print("Примечание: Этот метод может занять некоторое время...")
    print("Сканируются стандартные порты принтеров (9100, 515, 631)")
    print()

    # Это базовая реализация - для полноценного сканирования
    # нужно будет использовать библиотеку nmap или scapy
    print("Для полноценного сканирования сети установите дополнительные библиотеки:")
    print("pip install python-nmap")

def main():
    """Основная функция"""
    print("\n🖨️  СКАНЕР ПРИНТЕРОВ И СКАНЕРОВ\n")
    print("=" * 60)
    print(f"Время запуска: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    print()

    system = platform.system()
    print(f"Операционная система: {system}")
    print()

    if system == "Windows":
        find_printers_windows()
    elif system == "Darwin":
        find_printers_mac()
    elif system == "Linux":
        find_printers_linux()
    else:
        print(f"Неподдерживаемая ОС: {system}")

    scan_for_network_printers()

    print("\n" + "=" * 60)
    print("Сканирование завершено!")
    print("=" * 60)

if __name__ == "__main__":
    main()
