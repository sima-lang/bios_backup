import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.detect import Detect

def test_detect():
    detect = Detect()
    info = detect.get_system_info()
    
    if info:
        print(f"✅ Производитель: {info['manufacturer']}")
        print(f"✅ Модель: {info['model']}")
        print(f"✅ BIOS: {info['bios_version']}")
    else:
        print("❌ Не удалось определить систему")

if __name__ == "__main__":
    test_detect()