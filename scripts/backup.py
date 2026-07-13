import shutil
import os
from datetime import datetime

def backup_folder(source, backup_dir):
    """Cria backup automático de uma pasta"""
    timestamp = datetime.now().strftime("%d-%m-%Y_%H:%M:%S")
    backup_name = f"backup_{timestamp}"
    backup_path = os.path.join(backup_dir, backup_name)
    
    shutil.copytree(source, backup_path)
    print(f"✅ Backup criado: {backup_path}")

if __name__ == "__main__":
    backup_folder("./meus_documentos", "./backups")