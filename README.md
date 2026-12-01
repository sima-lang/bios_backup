[README(2).md](https://github.com/user-attachments/files/35689661/README.2.md)
# 🛡️ BIOS Backup

## ⚠️ ВАЖНОЕ ПРЕДУПРЕЖДЕНИЕ

**ЭТОТ ПРОЕКТ — ТЕСТОВЫЙ И УЧЕБНЫЙ!**

- Я **НЕ НЕСУ ОТВЕТСТВЕННОСТИ** за любые повреждения вашего оборудования, потерю данных или другие проблемы.
- Использование программы осуществляется на **ВАШ СОБСТВЕННЫЙ СТРАХ И РИСК**.
- Работа с BIOS — это потенциально опасная операция.
- Программа **НЕ ГАРАНТИРУЕТ** успешное создание бэкапа или восстановление BIOS.

**Используя эту программу, вы соглашаетесь с этими условиями.**

---

## 🚀 Описание
Универсальная программа для создания резервной копии BIOS перед его обновлением.

**Поддерживаемые производители:**
- HP (HP Image Assistant)
- Dell (Dell Command Update)
- Lenovo (Lenovo System Update)
- ASUS (MyASUS)
- Acer (Acer Care Center)

## 🔧 Технологии
- Python 3.12+
- Psutil (мониторинг питания)
- WMI (Windows)

## 📦 Установка
```bash
git clone https://github.com/sima-lang/bios_backup.git
cd bios_backup
pip install -r requirements.txt
python main.py
