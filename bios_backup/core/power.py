"""
power.py — Проверка питания
"""
import psutil

class Power:
    def check(self):
        """Проверяет питание перед обновлением"""
        try:
            battery = psutil.sensors_battery()
            
            if battery is None:
                return "✅ ПК работает от сети (батарея не обнаружена)"
            
            if not battery.power_plugged:
                return f"❌ Подключи ноутбук к сети! (Батарея: {battery.percent}%)"
            
            if battery.percent < 50:
                return f"❌ Заряди батарею! ({battery.percent}%)"
            
            if battery.percent < 100:
                return f"✅ Батарея заряжена: {battery.percent}%"
            
            return f"✅ Батарея полностью заряжена: {battery.percent}%"
            
        except Exception as e:
            return f"❌ Ошибка проверки питания: {e}"