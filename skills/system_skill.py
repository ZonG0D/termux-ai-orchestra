import subprocess
import json
from typing import Any, Dict

class SystemSkill:
    """Professional skill for querying Android/Termux system state."""
    def __init__(self):
        self.name = "system"
        self.description = "Provides real-time telemetry on battery, storage, and process load."

    def get_battery(self) -> Dict[str, Any]:
        """Interacts with termux-api for battery health."""
        res = subprocess.run(["termux-battery", "-p"], capture_output=True, text=True)
        if res.returncode == 0:
            try:
                # termux-battery -p returns JSON format in newer versions or key=val
                data = json.loads(res.stdout)
                return {"status": "success", "data": data}
            except json.JSONDecodeError:
                # Fallback for simple key=value if needed
                return {"status": "success", "raw": res.stdout.strip()}
        return {"status": "error", "message": res.stderr}

    def get_storage(self) -> Dict[str, Any]:
        """Reports free space on user storage and internal home."""
        res = subprocess.run(["df", "-h"], capture_output=True, text=True)
        return {"status": "success", "data": res.stdout}

    def get_top_processes(self) -> Dict[str, Any]:
        """Returns top 5 CPU consuming processes."""
        res = subprocess.run(["top", "-n", "1", "-b"], capture_output=True, text=True)
        return {"status": "success", "data": res.stdout}