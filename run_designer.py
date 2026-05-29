import os
import PySide6

# Путь к designer.exe
site_packages = os.path.dirname(PySide6.__file__)
designer_path = os.path.join(site_packages, "designer.exe")

print(f"Запускаю: {designer_path}")
os.startfile(designer_path)