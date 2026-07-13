import os
import time

def cleanup_old_files(folder, days=30):
    """Remove arquivos não modificados há X dias"""
    current_time = time.time()
    deleted_count = 0
    
    for filename in os.listdir(folder):
        file_path = os.path.join(folder, filename)
        file_age = (current_time - os.path.getmtime(file_path)) / (24 * 3600)
        
        if file_age > days:
            os.remove(file_path)
            print(f"🗑️  Deletado: {filename}")
            deleted_count += 1
    
    print(f"✅ {deleted_count} arquivo(s) removido(s)")

# Uso
cleanup_old_files("./downloads", days=30)