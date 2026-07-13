import os
import re

def rename_files(folder, pattern, replacement):
    """Renomeia arquivos automaticamente"""
    for filename in os.listdir(folder):
        if os.path.isfile(os.path.join(folder, filename)):
            new_name = re.sub(pattern, replacement, filename)
            old_path = os.path.join(folder, filename)
            new_path = os.path.join(folder, new_name)
            os.rename(old_path, new_path)
            print(f"📝 {filename} → {new_name}")

if __name__ == "__main__":
    rename_files("./imagens", r"IMG_", "Foto_")