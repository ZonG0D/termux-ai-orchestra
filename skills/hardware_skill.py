import subprocess
from typing import Any, Dict

class HardwareSkill:
    """Professional skill for controlling and querying physical device hardware."""
    def __init__(self):
        self.name = "hardware"
        self.description = "Interacts with flashlight, volume levels, screen brightness, and sensors."

    def set_flashlight(self, state: str) -> Dict[str, Any]:
        """Turns the flashlight on or off."""
        cmd = f"termux-torch {state}" # 'on' or 'off'
        res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return {"status": "success" if res.returncode == 0 else "error", "message": res.stdout}

    def set_volume(self, level: int) -> Dict[str, Any]:
        """Sets the device media volume (0-15 typically)."""
        res = subprocess.run(f"termux-volume -m {level}", shell=True, capture_output=True, text=True)
        return {"status": "success" if res.returncode == 0 else "error", "message": res.stdout}

    def get_screen_brightness(self) -> Dict[str, Any]:
        """Queries current screen brightness setting."""
        res = subprocess.run("termux-brightness", capture_output=True, text=True)
        return {"status": "success", "data": res.stdout}

    def set_brightness(self, level: int) -> Dict[str, Any]:
        """Sets screen brightness (0-255)."""
        res = subprocess.run(f"termux-brightness {level}", shell=True, capture_output=True, text=True)
        return {"status": "success" if res.returncode == 0 else "error", "message": res.stdout}