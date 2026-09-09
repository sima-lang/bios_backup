"""
backup.py — Создание бэкапа BIOS (универсальный)
"""
import os
import subprocess
from datetime import datetime

class Backup:
    def __init__(self, backup_dir="backup"):
        self.backup_dir = backup_dir
        self.last_backup = None
        os.makedirs(backup_dir, exist_ok=True)
    
    def create(self, manufacturer):
        """Создаёт бэкап в зависимости от производителя"""
        
        # 1. Универсальный метод (информационный бэкап)
        result = self._universal_backup()
        if result:
            return result
        
        # 2. Методы для конкретных производителей
        if "HP" in manufacturer or "Hewlett" in manufacturer:
            return self._hp_backup()
        elif "Dell" in manufacturer:
            return self._dell_backup()
        elif "Lenovo" in manufacturer:
            return self._lenovo_backup()
        elif "ASUS" in manufacturer:
            return self._asus_backup()
        elif "Acer" in manufacturer:
            return self._acer_backup()
        else:
            return self._fallback_backup()
    
    def _universal_backup(self):
        """Универсальный метод через WMI (информационный бэкап)"""
        try:
            result = subprocess.run(
                ["wmic", "bios", "get", "smbiosbiosversion"],
                capture_output=True, text=True
            )
            
            if result.returncode == 0:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filepath = os.path.join(self.backup_dir, f"bios_info_{timestamp}.txt")
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(f"BIOS Information Backup\n")
                    f.write(f"Date: {datetime.now().isoformat()}\n")
                    f.write(f"Version: {result.stdout.strip()}\n")
                    f.write(f"System: {os.environ.get('COMPUTERNAME', 'Unknown')}\n")
                
                self.last_backup = filepath
                return f"✅ Информационный бэкап сохранён: {filepath}"
        except:
            pass
        return None
    
    def _hp_backup(self):
        """HP: используем HP Image Assistant"""
        paths = [
            r"C:\Program Files\HP\HP Image Assistant\HPImageAssistant.exe",
            r"C:\Program Files (x86)\HP\HP Image Assistant\HPImageAssistant.exe"
        ]
        
        for path in paths:
            if os.path.exists(path):
                subprocess.Popen([path])
                return f"✅ HP Image Assistant запущен\n💡 Создайте бэкап вручную через интерфейс"
        
        return "⚠️ HP Image Assistant не найден\n💡 Установите HP Support Assistant"
    
    def _dell_backup(self):
        """Dell: используем Dell Command Update"""
        paths = [
            r"C:\Program Files\Dell\CommandUpdate\dcu-cli.exe",
            r"C:\Program Files (x86)\Dell\CommandUpdate\dcu-cli.exe"
        ]
        
        for path in paths:
            if os.path.exists(path):
                subprocess.Popen([path])
                return f"✅ Dell Command Update запущен"
        
        return "⚠️ Dell Command Update не найден\n💡 Установите Dell SupportAssist"
    
    def _lenovo_backup(self):
        """Lenovo: используем Lenovo System Update"""
        paths = [
            r"C:\Program Files\Lenovo\System Update\Tvsu.exe",
            r"C:\Program Files (x86)\Lenovo\System Update\Tvsu.exe"
        ]
        
        for path in paths:
            if os.path.exists(path):
                subprocess.Popen([path])
                return f"✅ Lenovo System Update запущен"
        
        return "⚠️ Lenovo System Update не найден\n💡 Установите Lenovo Vantage"
    
    def _asus_backup(self):
        """ASUS: используем MyASUS"""
        paths = [
            r"C:\Program Files\ASUS\MyASUS\MyASUS.exe",
            r"C:\Program Files (x86)\ASUS\MyASUS\MyASUS.exe"
        ]
        
        for path in paths:
            if os.path.exists(path):
                subprocess.Popen([path])
                return f"✅ MyASUS запущен"
        
        return "⚠️ MyASUS не найден\n💡 Установите MyASUS из Microsoft Store"
    
    def _acer_backup(self):
        """Acer: используем Acer Care Center"""
        paths = [
            r"C:\Program Files\Acer\Acer Care Center\ACC.exe",
            r"C:\Program Files (x86)\Acer\Acer Care Center\ACC.exe"
        ]
        
        for path in paths:
            if os.path.exists(path):
                subprocess.Popen([path])
                return f"✅ Acer Care Center запущен"
        
        return "⚠️ Acer Care Center не найден"
    
    def _fallback_backup(self):
        """Метод, если производитель не определён"""
        return """
⚠️ Не удалось определить производителя.

💡 Рекомендации:
1. Используйте утилиту производителя для создания бэкапа BIOS
2. Для HP: HP Image Assistant
3. Для Dell: Dell Command Update
4. Для Lenovo: Lenovo System Update
5. Для ASUS: MyASUS

🔗 Ссылки на утилиты:
- HP: https://hp.com/support
- Dell: https://dell.com/support
- Lenovo: https://lenovo.com/support
- ASUS: https://asus.com/support
"""