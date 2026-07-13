from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

class AutomationHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            print(f"📁 Novo arquivo detectado: {event.src_path}")
            # Aqui você pode adicionar sua lógica

if __name__ == "__main__":
    observer = Observer()
    observer.schedule(AutomationHandler(), path="./uploads", recursive=False)
    observer.start()

    try:
        print("🔍 Monitorando pasta...")
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()