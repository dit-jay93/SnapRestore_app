import subprocess
import os

def run_as_admin(cmd_list):
    cmd_str = " ".join(cmd_list)
    applescript = f'do shell script "{cmd_str}" with administrator privileges'
    try:
        subprocess.run(["osascript", "-e", applescript], check=True)
        return True
    except:
        return False

def get_disk_info(path):
    st = os.statvfs(path)
    free = st.f_bavail * st.f_frsize
    total = st.f_blocks * st.f_frsize
    return free, total
