#!/usr/bin/env python3
"""
Network Scanner - сканирует локальную сеть и находит устройства
"""

import socket
import platform
import subprocess
import re
from datetime import datetime

def get_local_ip():
    """Получает локальный IP адрес компьютера"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except Exception as e:
        return f"Ошибка: {e}"

def scan_network():
    """Сканирует сеть и показывает доступные устройства"""
    print("=" * 60)
    print("СКАНИРОВАНИЕ СЕТИ")
    print("=" * 60)
    print(f"Время запуска: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()

    local_ip = get_local_ip()
    print(f"Ваш локальный IP адрес: {local_ip}")
    print()

    system = platform.system()

    if system == "Windows":
        # Для Windows используем arp -a
        print("Сканирование устройств в сети (Windows)...")
        try:
            result = subprocess.run(['arp', '-a'], capture_output=True, text=True, encoding='cp866', errors='ignore')
            print(result.stdout)
        except Exception as e:
            print(f"Ошибка сканирования: {e}")

    elif system == "Darwin":  # macOS
        print("Сканирование устройств в сети (macOS)...")
        try:
            result = subprocess.run(['arp', '-a'], capture_output=True, text=True)
            print(result.stdout)
        except Exception as e:
            print(f"Ошибка сканирования: {e}")

    else:  # Linux
        print("Сканирование устройств в сети (Linux)...")
        try:
            result = subprocess.run(['arp', '-a'], capture_output=True, text=True)
            print(result.stdout)
        except Exception as e:
            print(f"Ошибка сканирования: {e}")

def get_network_info():
    """Получает информацию о сетевых подключениях"""
    print("\n" + "=" * 60)
    print("ИНФОРМАЦИЯ О СЕТЕВЫХ ПОДКЛЮЧЕНИЯХ")
    print("=" * 60)

    system = platform.system()

    if system == "Windows":
        try:
            result = subprocess.run(['ipconfig'], capture_output=True, text=True, encoding='cp866', errors='ignore')
            print(result.stdout)
        except Exception as e:
            print(f"Ошибка: {e}")

    elif system == "Darwin":  # macOS
        try:
            result = subprocess.run(['ifconfig'], capture_output=True, text=True)
            print(result.stdout)
        except Exception as e:
            print(f"Ошибка: {e}")

    else:  # Linux
        try:
            result = subprocess.run(['ifconfig'], capture_output=True, text=True)
            print(result.stdout)
        except Exception as e:
            print(f"Ошибка: {e}")

if __name__ == "__main__":
    print("\n🔍 СКАНЕР СЕТИ\n")
    scan_network()
    get_network_info()
    print("\n" + "=" * 60)
    print("Сканирование завершено!")
    print("=" * 60)
