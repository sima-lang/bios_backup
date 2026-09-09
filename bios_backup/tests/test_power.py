import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.power import Power

def test_power():
    power = Power()
    status = power.check()
    print(f"🔋 {status}")

if __name__ == "__main__":
    test_power()