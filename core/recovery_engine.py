import subprocess
import os
import re
from PySide6.QtCore import QObject, Signal

class RecoveryWorker(QObject):
    progress_updated = Signal(dict)
    finished = Signal(bool, str)

    def __init__(self, items, dest):
        super().__init__()
        self.items = items
        self.dest = dest
        self._running = True

    def get_safe_path(self, path):
        if not os.path.exists(path): return path
        base, ext = os.path.splitext(path)
        i = 1
        while os.path.exists(f"{base}_recovered_{i:03d}{ext}"): i += 1
        return f"{base}_recovered_{i:03d}{ext}"

    def run(self):
        for item in self.items:
            if not self._running: break
            target = self.get_safe_path(os.path.join(self.dest, os.path.basename(item)))
            # rsync -avXE: 메타데이터 및 확장속성 보존
            cmd = ["rsync", "-avXE", "--progress", item, target]
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, text=True)
            
            for line in proc.stdout:
                match = re.search(r'(\d+)%\s+([\d.]+[a-zA-Z/s]+)', line)
                if match:
                    self.progress_updated.emit({
                        "percent": int(match.group(1)),
                        "speed": match.group(2),
                        "file": os.path.basename(item)
                    })
            proc.wait()
        self.finished.emit(True, "Recovery Job Complete")
