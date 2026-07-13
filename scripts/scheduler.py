import schedule
import time
from backup import backup_folder
from cleanup import cleanup_old_files

def tarefa_periodica():
    print(f"⏰ Tarefa executada em {time.strftime('%H:%M:%S')}")

if __name__ == "__main__":
    # Agendar tarefas
    schedule.every().day.at("09:00").do(backup_folder, "./meus_documentos", "./backups")
    schedule.every(2).hours.do(tarefa_periodica)
    schedule.every().monday.at("10:30").do(cleanup_old_files, "./downloads", 30)

    print("📅 Scheduler iniciado...")
    while True:
        schedule.run_pending()
        time.sleep(1)