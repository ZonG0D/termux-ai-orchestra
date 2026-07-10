import subprocess
from typing import Any, Dict

class MediaSkill:
    """Professional skill for controlling media playback."""
    def __init__(self):
        self.name = "media"
        self.description = "Controls device audio playback and player state."

    def play(self) -> Dict[str, Any]:
        res = subprocess.run("termux-media-player play", shell=True, capture_output=True, text=True)
        return {"status": "success" if res.returncode == 0 else "error", "stdout": res.stdout}

    def pause(self) -> Dict[str, Any]:
        res = subprocess.run("termux-media-player pause", shell=True, capture_output=True, text=True)
        return {"status": "success" if res.returncode == 0 else "error", "stdout": res.stdout}

    def stop(self) -> Dict[str, Any]:
        res = subprocess.run("termux-media-player stop", shell=True, capture_output=True, text=True)
        return {"status": "success" if res.returncode == 0 else "error", "stdout": res.stdout}

    def list_playlist(self) -> Dict[str, Any]:
        res = subprocess.run("termux-media-player list", shell=True, capture_output=True, text=True)
        return {"status": "success", "data": res.stdout}