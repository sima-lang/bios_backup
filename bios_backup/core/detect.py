"""
detect.py — Определение модели ноутбука
"""
import subprocess
import platform
import re

class Detect:
    def get_system_info(self):
        """Определяет производителя, модель и версию BIOS"""
        try:
            system = platform.system()
            
            if system == "Windows":
                return self._get_windows_info()
            elif system == "Linux":
                return self._get_linux_info()
            else:
                return None
                
        except Exception as e:
            print(f"Ошибка определения системы: {e}")
            return None
    
    def _get_windows_info(self):
        """Определяет информацию через WMI (Windows)"""
        try:
            # Производитель
            result = subprocess.run(
                ["wmic", "csproduct", "get", "vendor"],
                capture_output=True, text=True
            )
            lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
            manufacturer = lines[1].strip() if len(lines) > 1 else "Неизвестно"
            
            # Модель
            result = subprocess.run(
                ["wmic", "csproduct", "get", "name"],
                capture_output=True, text=True
            )
            lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
            model = lines[1].strip() if len(lines) > 1 else "Неизвестно"
            
            # BIOS версия
            result = subprocess.run(
                ["wmic", "bios", "get", "smbiosbiosversion"],
                capture_output=True, text=True
            )
            lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
            bios_version = lines[1].strip() if len(lines) > 1 else "Неизвестно"
            
            # Если не удалось через wmic, пробуем через системные переменные
            if manufacturer == "Неизвестно" or model == "Неизвестно":
                manufacturer = self._get_manufacturer_fallback()
                model = self._get_model_fallback()
            
            return {
                "manufacturer": manufacturer,
                "model": model,
                "bios_version": bios_version,
                "os": "Windows"
            }
            
        except Exception as e:
            print(f"Ошибка WMI: {e}")
            return self._get_fallback_info()
    
    def _get_manufacturer_fallback(self):
        """Запасной метод определения производителя"""
        try:
            result = subprocess.run(
                ["wmic", "computersystem", "get", "manufacturer"],
                capture_output=True, text=True
            )
            lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
            return lines[1].strip() if len(lines) > 1 else "Неизвестно"
        except:
            return "Неизвестно"
    
    def _get_model_fallback(self):
        """Запасной метод определения модели"""
        try:
            result = subprocess.run(
                ["wmic", "computersystem", "get", "model"],
                capture_output=True, text=True
            )
            lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
            return lines[1].strip() if len(lines) > 1 else "Неизвестно"
        except:
            return "Неизвестно"
    
    def _get_fallback_info(self):
        """Возвращает базовую информацию, если WMI не работает"""
        try:
            import winreg
            
            # Пробуем достать из реестра
            manufacturer = "Неизвестно"
            model = "Неизвестно"
            
            try:
                key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\SystemInformation")
                manufacturer, _ = winreg.QueryValueEx(key, "SystemManufacturer")
                model, _ = winreg.QueryValueEx(key, "SystemProductName")
                winreg.CloseKey(key)
            except:
                pass
            
            return {
                "manufacturer": manufacturer,
                "model": model,
                "bios_version": "Неизвестно",
                "os": "Windows"
            }
        except:
            return {
                "manufacturer": "Неизвестно",
                "model": "Неизвестно",
                "bios_version": "Неизвестно",
                "os": "Windows"
            }
    
    def _get_linux_info(self):
        """Определяет информацию через dmidecode (Linux)"""
        try:
            # Производитель
            result = subprocess.run(
                ["sudo", "dmidecode", "-s", "system-manufacturer"],
                capture_output=True, text=True
            )
            manufacturer = result.stdout.strip() or "Неизвестно"
            
            # Модель
            result = subprocess.run(
                ["sudo", "dmidecode", "-s", "system-product-name"],
                capture_output=True, text=True
            )
            model = result.stdout.strip() or "Неизвестно"
            
            # BIOS версия
            result = subprocess.run(
                ["sudo", "dmidecode", "-s", "bios-version"],
                capture_output=True, text=True
            )
            bios_version = result.stdout.strip() or "Неизвестно"
            
            return {
                "manufacturer": manufacturer,
                "model": model,
                "bios_version": bios_version,
                "os": "Linux"
            }
            
        except Exception as e:
            print(f"Ошибка dmidecode: {e}")
            return {
                "manufacturer": "Неизвестно",
                "model": "Неизвестно",
                "bios_version": "Неизвестно",
                "os": "Linux"
            }
    
    def get_manufacturer(self):
        """Возвращает только производителя"""
        info = self.get_system_info()
        return info.get("manufacturer", "Неизвестно") if info else "Неизвестно"
    
    def get_model(self):
        """Возвращает только модель"""
        info = self.get_system_info()
        return info.get("model", "Неизвестно") if info else "Неизвестно"
    
    def get_bios_version(self):
        """Возвращает только версию BIOS"""
        info = self.get_system_info()
        return info.get("bios_version", "Неизвестно") if info else "Неизвестно"
    
    def is_laptop(self):
        """Проверяет, является ли система ноутбуком"""
        try:
            import psutil
            battery = psutil.sensors_battery()
            return battery is not None
        except:
            return False