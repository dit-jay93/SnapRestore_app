import subprocess
import re
from datetime import datetime
from utils.helpers import run_as_admin

class SnapshotEngine:
    @staticmethod
    def create_snapshot(volume_path, tag="CARD"):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        # tmutil은 권한이 필요할 수 있으므로 helpers 사용 가능
        cmd = ["tmutil", "localsnapshot"] # 전체 볼륨 대상
        try:
            subprocess.run(cmd, check=True, capture_output=True)
            return True, f"Snapshot Created: {tag}_{timestamp}"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def list_snapshots(volume_path):
        try:
            result = subprocess.run(["tmutil", "listlocalsnapshots", volume_path], 
                                     capture_output=True, text=True)
            snapshots = re.findall(r'com\.apple\.TimeMachine\.(\d{14})\..+', result.stdout)
            return snapshots
        except:
            return []
