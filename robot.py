import time
import sys
from datetime import datetime

print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Симулятор робота запущен!")
x, y = 0, 0
try:
    while True:
        x += 1
        y += 1
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Робот в координатах: X={x}, Y={y}")
        time.sleep(2)
except KeyboardInterrupt:
    print("\nСимуляция остановлена.")
    sys.exit(0)
