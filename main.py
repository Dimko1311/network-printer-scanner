#!/usr/bin/env python3
"""
Главный файл для запуска сканирования сети и принтеров
"""

import network_scanner
import printer_scanner

def main():
    print("\n" + "="*70)
    print(" " * 15 + "СКАНЕР СЕТИ И УСТРОЙСТВ")
    print("="*70)
    print()
    print("Этот инструмент поможет вам:")
    print("  1. Просканировать локальную сеть")
    print("  2. Найти доступные устройства")
    print("  3. Обнаружить принтеры и сканеры")
    print()
    print("="*70)

    input("\nНажмите Enter для начала сканирования...")

    # Сканирование сети
    network_scanner.scan_network()
    network_scanner.get_network_info()

    print("\n")
    input("Нажмите Enter для сканирования принтеров...")

    # Поиск принтеров
    printer_scanner.main()

    print("\n")
    print("="*70)
    print(" " * 20 + "ВСЕ ГОТОВО!")
    print("="*70)
    print()

if __name__ == "__main__":
    main()
